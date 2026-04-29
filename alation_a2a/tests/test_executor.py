"""AlationAgentExecutor — translates A2A requests into upstream streaming calls
and translates upstream deltas back into A2A TaskStatusUpdateEvents."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator

import pytest
from a2a.server.agent_execution import RequestContext
from a2a.server.context import ServerCallContext
from a2a.server.events.event_queue import EventQueue
from a2a.types import (
    Message,
    Part,
    Role,
    SendMessageRequest,
    TaskState,
    TaskStatusUpdateEvent,
)

from alation_a2a.auth import AUTH_STATE_KEY, AuthContext
from alation_a2a.executor import AlationAgentExecutor
from alation_a2a.upstream import UpstreamAuthError, UpstreamError

TERMINAL_STATES = {
    TaskState.TASK_STATE_COMPLETED,
    TaskState.TASK_STATE_FAILED,
    TaskState.TASK_STATE_CANCELED,
    TaskState.TASK_STATE_REJECTED,
    TaskState.TASK_STATE_AUTH_REQUIRED,
}


class _FakeStreamClient:
    """Stand-in for AlationStreamClient used in tests. Configurable deltas or raise."""

    def __init__(self, deltas: list[str] | None = None, raises: Exception | None = None):
        self._deltas = deltas or []
        self._raises = raises
        self.captured_kwargs: dict = {}

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return None

    async def stream(self, slug: str, *, message: str, bearer: str) -> AsyncIterator[str]:
        self.captured_kwargs = {"slug": slug, "message": message, "bearer": bearer}
        if self._raises:
            raise self._raises
        for d in self._deltas:
            yield d


def _make_request_context(
    *, user_text: str = "hi", auth: AuthContext | None = AuthContext(kind="bearer", token="tok")
) -> RequestContext:
    call_ctx = ServerCallContext()
    if auth is not None:
        call_ctx.state[AUTH_STATE_KEY] = auth
    msg = Message(role=Role.ROLE_USER, parts=[Part(text=user_text)])
    req = SendMessageRequest(message=msg)
    return RequestContext(call_context=call_ctx, request=req)


async def _run_and_collect(executor: AlationAgentExecutor, ctx: RequestContext) -> list:
    """Run executor and collect all events. Uses timeout polling like EventConsumer.

    a2a-sdk's EventQueue (python <=3.12 path) does not raise on close from
    `dequeue_event`; the canonical pattern is `asyncio.wait_for(..., timeout)`
    with a short poll and fall-through on close.
    """
    main = EventQueue()
    child = await main.tap()  # Must tap BEFORE execute — child only sees future events.

    async def drain() -> list:
        events: list = []
        while True:
            try:
                event = await asyncio.wait_for(child.dequeue_event(), timeout=0.2)
            except (asyncio.TimeoutError, Exception):  # noqa: BLE001
                return events
            child.task_done()
            events.append(event)
            if (
                isinstance(event, TaskStatusUpdateEvent)
                and event.status.state in TERMINAL_STATES
            ):
                return events

    drain_task = asyncio.create_task(drain())
    await executor.execute(ctx, main)
    events = await asyncio.wait_for(drain_task, timeout=3.0)
    await main.close(immediate=True)
    return events


def _text_of(event: TaskStatusUpdateEvent) -> str:
    if not event.status.HasField("message"):
        return ""
    return "".join(p.text for p in event.status.message.parts if p.text)


@pytest.mark.asyncio
async def test_happy_path_emits_submit_working_deltas_complete():
    fake = _FakeStreamClient(deltas=["Hello", ", world", "!"])
    executor = AlationAgentExecutor(
        slug="catalog_context_search_agent", stream_client_factory=lambda: fake
    )
    ctx = _make_request_context(user_text="hi")
    events = await _run_and_collect(executor, ctx)

    # First event should put task in WORKING (or SUBMITTED); last must be COMPLETED.
    states = [e.status.state for e in events if isinstance(e, TaskStatusUpdateEvent)]
    assert TaskState.TASK_STATE_WORKING in states
    assert states[-1] == TaskState.TASK_STATE_COMPLETED

    # Delta text is forwarded verbatim across the working updates.
    working_deltas = [
        _text_of(e)
        for e in events
        if isinstance(e, TaskStatusUpdateEvent) and e.status.state == TaskState.TASK_STATE_WORKING
    ]
    assert "".join(working_deltas) == "Hello, world!"


@pytest.mark.asyncio
async def test_forwards_slug_message_and_bearer_to_upstream():
    fake = _FakeStreamClient(deltas=["ok"])
    executor = AlationAgentExecutor(
        slug="query_flow_agent", stream_client_factory=lambda: fake
    )
    ctx = _make_request_context(
        user_text="revenue by region",
        auth=AuthContext(kind="bearer", token="my-token"),
    )
    _ = await _run_and_collect(executor, ctx)

    assert fake.captured_kwargs == {
        "slug": "query_flow_agent",
        "message": "revenue by region",
        "bearer": "my-token",
    }


@pytest.mark.asyncio
async def test_missing_auth_context_emits_auth_required():
    fake = _FakeStreamClient(deltas=["never yielded"])
    executor = AlationAgentExecutor(
        slug="catalog_search_agent", stream_client_factory=lambda: fake
    )
    ctx = _make_request_context(auth=None)
    events = await _run_and_collect(executor, ctx)

    terminal = events[-1]
    assert isinstance(terminal, TaskStatusUpdateEvent)
    assert terminal.status.state == TaskState.TASK_STATE_AUTH_REQUIRED
    # Upstream must not have been called.
    assert fake.captured_kwargs == {}


@pytest.mark.asyncio
async def test_upstream_401_emits_auth_required():
    fake = _FakeStreamClient(raises=UpstreamAuthError("bad token"))
    executor = AlationAgentExecutor(
        slug="bi_report_agent", stream_client_factory=lambda: fake
    )
    ctx = _make_request_context()
    events = await _run_and_collect(executor, ctx)

    terminal = events[-1]
    assert isinstance(terminal, TaskStatusUpdateEvent)
    assert terminal.status.state == TaskState.TASK_STATE_AUTH_REQUIRED


@pytest.mark.asyncio
async def test_generic_upstream_error_emits_failed():
    fake = _FakeStreamClient(raises=UpstreamError("503"))
    executor = AlationAgentExecutor(
        slug="deep_research_agent", stream_client_factory=lambda: fake
    )
    ctx = _make_request_context()
    events = await _run_and_collect(executor, ctx)

    terminal = events[-1]
    assert isinstance(terminal, TaskStatusUpdateEvent)
    assert terminal.status.state == TaskState.TASK_STATE_FAILED
