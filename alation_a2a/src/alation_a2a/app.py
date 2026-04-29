"""Starlette app factory — wires registry + executor + auth middleware.

One Starlette app hosts N Alation agents. Each agent slug gets:
  - `GET  /agents/<slug>/.well-known/agent-card.json`  (public, no Bearer)
  - `POST /agents/<slug>/`                             (JSON-RPC, requires Bearer)

The upstream Alation client is parameterised so tests (and deployments that
want a different base URL) can construct the app cleanly.
"""

from __future__ import annotations

from collections.abc import Callable

from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
from a2a.server.tasks import InMemoryTaskStore
from starlette.applications import Starlette

from .auth import BearerAuthMiddleware, BearerContextBuilder
from .executor import AlationAgentExecutor
from .registry import AGENTS, build_agent_card
from .upstream import AlationStreamClient

DEFAULT_ALATION_BASE_URL = "https://ecolab.alationcloud.com"


def build_app(
    *,
    alation_base_url: str | None = None,
    public_base_url: str = "",
    stream_client_factory: Callable[[], AlationStreamClient] | None = None,
) -> Starlette:
    """Construct the Starlette app mounting every registered Alation agent.

    Args:
        alation_base_url: Upstream Alation instance URL. Used if
            `stream_client_factory` is not supplied.
        public_base_url: Where the Function is reachable (used in card URLs).
            Can be blank for tests — A2A clients still work via relative paths.
        stream_client_factory: Override for tests; returns a context-managed
            streaming client per invocation.
    """
    alation_base_url = alation_base_url or DEFAULT_ALATION_BASE_URL
    if stream_client_factory is None:
        def _factory() -> AlationStreamClient:
            return AlationStreamClient(base_url=alation_base_url)
        stream_client_factory = _factory

    routes: list = []
    for slug in AGENTS:
        rpc_url = f"/agents/{slug}/"
        agent_url = f"{public_base_url.rstrip('/')}/agents/{slug}"
        card = build_agent_card(slug, base_url=agent_url)

        handler = DefaultRequestHandler(
            agent_executor=AlationAgentExecutor(
                slug=slug, stream_client_factory=stream_client_factory
            ),
            task_store=InMemoryTaskStore(),
            agent_card=card,
        )
        routes.extend(
            create_agent_card_routes(
                agent_card=card,
                card_url=f"/agents/{slug}/.well-known/agent-card.json",
            )
        )
        routes.extend(
            create_jsonrpc_routes(
                request_handler=handler,
                rpc_url=rpc_url,
                context_builder=BearerContextBuilder(),
            )
        )

    app = Starlette(routes=routes)
    app.add_middleware(BearerAuthMiddleware)
    return app
