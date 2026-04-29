"""A2A AgentExecutor for a single Alation agent slug.

One `AlationAgentExecutor` instance per Alation agent. It:
  1. Reads the caller's Bearer token from `call_context.state["auth"]`.
  2. Extracts the user's text from the incoming A2A Message.
  3. Streams from Alation via `AlationStreamClient`, emitting text deltas to
     the A2A `EventQueue` as `TaskStatusUpdateEvent`s.
  4. Emits a terminal state: COMPLETED, FAILED, or AUTH_REQUIRED.
"""

from __future__ import annotations

import logging
from collections.abc import Callable

from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events.event_queue import EventQueue
from a2a.server.tasks.task_updater import TaskUpdater
from a2a.types import Message, Part, Task, TaskState, TaskStatus

from .auth import AUTH_STATE_KEY, AuthContext
from .upstream import AlationStreamClient, UpstreamAuthError, UpstreamError

logger = logging.getLogger(__name__)


def _join_user_text(message: Message | None) -> str:
    if message is None:
        return ""
    chunks: list[str] = []
    for part in message.parts:
        if part.text:
            chunks.append(part.text)
    return "".join(chunks)


def _agent_message(updater: TaskUpdater, text: str) -> Message:
    return updater.new_agent_message(parts=[Part(text=text)])


class AlationAgentExecutor(AgentExecutor):
    """Bridges A2A JSON-RPC requests to Alation's streaming agent API."""

    def __init__(
        self,
        slug: str,
        *,
        stream_client_factory: Callable[[], AlationStreamClient],
    ) -> None:
        self._slug = slug
        self._make_client = stream_client_factory

    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        task_id = context.task_id
        context_id = context.context_id

        # SDK contract: the first event on the queue must be a Task (for async/streaming
        # replies) or a Message (for immediate replies). Subsequent TaskStatusUpdateEvent
        # objects track progress. We always stream, so the initial event is a Task.
        initial_task = Task(
            id=task_id,
            context_id=context_id,
            status=TaskStatus(state=TaskState.TASK_STATE_SUBMITTED),
        )
        await event_queue.enqueue_event(initial_task)

        updater = TaskUpdater(
            event_queue=event_queue,
            task_id=task_id,
            context_id=context_id,
        )

        auth: AuthContext | None = context.call_context.state.get(AUTH_STATE_KEY)
        if auth is None or auth.kind != "bearer" or not auth.token:
            await updater.requires_auth(
                message=_agent_message(
                    updater,
                    "Missing or invalid Authorization: Bearer <alation api_access_token>.",
                )
            )
            return

        user_text = _join_user_text(context.message)
        if not user_text:
            await updater.failed(
                message=_agent_message(updater, "Request message contained no text.")
            )
            return

        try:
            async with self._make_client() as client:
                async for delta in client.stream(
                    self._slug, message=user_text, bearer=auth.token
                ):
                    if not delta:
                        continue
                    await updater.update_status(
                        state=self._working_state(),
                        message=_agent_message(updater, delta),
                    )
        except UpstreamAuthError as e:
            logger.info("Upstream rejected bearer for %s: %s", self._slug, e)
            await updater.requires_auth(
                message=_agent_message(
                    updater,
                    "Alation rejected the provided api_access_token.",
                )
            )
            return
        except UpstreamError as e:
            logger.warning("Upstream error for %s: %s", self._slug, e)
            await updater.failed(
                message=_agent_message(updater, f"Upstream Alation error: {e}")
            )
            return

        await updater.complete()

    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        updater = TaskUpdater(
            event_queue=event_queue,
            task_id=context.task_id,
            context_id=context.context_id,
        )
        await updater.cancel()

    @staticmethod
    def _working_state():
        return TaskState.TASK_STATE_WORKING
