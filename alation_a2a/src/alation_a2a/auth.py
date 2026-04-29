"""Bearer auth middleware + ServerCallContext seam for the Alation → A2A wrapper.

Flow A (ADR-0003): the A2A caller presents an Alation-issued api_access_token
in `Authorization: Bearer ...`. This module extracts it, attaches an
`AuthContext` to both the Starlette request state and the A2A `ServerCallContext`,
and 401s on anything malformed. Alation is the final authority on the token —
we do not introspect (ADR-0004).

The `AuthContext.kind` tag is the seam for ADRs 0003's Flow B / Flow C: adding
them means a new middleware branch that sets `kind="service_account"` or
`kind="azure_ad_exchanged"` without touching the executor.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from a2a.server.context import ServerCallContext
from a2a.server.routes.common import ServerCallContextBuilder
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.types import ASGIApp

AUTH_STATE_KEY = "auth"


@dataclass(frozen=True)
class AuthContext:
    """Opaque auth envelope the executor reads from call_context.state.

    v1 only emits `kind="bearer"`. The tag exists so Flows B and C can slot in
    as additional middleware branches without changing the executor contract.
    """

    kind: Literal["bearer"]
    token: str


def _extract_bearer(header_value: str | None) -> str | None:
    if not header_value:
        return None
    parts = header_value.split(" ", 1)
    if len(parts) != 2:
        return None
    scheme, token = parts
    if scheme.lower() != "bearer":
        return None
    token = token.strip()
    if not token:
        return None
    return token


class BearerAuthMiddleware(BaseHTTPMiddleware):
    """Validates `Authorization: Bearer <token>` and attaches AuthContext to request.state.

    Requests missing or malformed auth get a 401 before the route handler runs.
    Well-known agent-card and health paths are exempt.
    """

    EXEMPT_SUFFIXES = ("/.well-known/agent-card.json", "/healthz")

    def __init__(self, app: ASGIApp) -> None:
        super().__init__(app)

    async def dispatch(self, request: Request, call_next):  # type: ignore[override]
        path = request.url.path
        if any(path.endswith(suffix) for suffix in self.EXEMPT_SUFFIXES):
            return await call_next(request)

        token = _extract_bearer(request.headers.get("authorization"))
        if token is None:
            return JSONResponse(
                {"error": "unauthorized", "detail": "Authorization: Bearer <token> required"},
                status_code=401,
            )
        request.state.auth = AuthContext(kind="bearer", token=token)
        return await call_next(request)


def build_server_call_context(request: Request) -> ServerCallContext:
    """Construct a `ServerCallContext` whose state carries the incoming AuthContext.

    The a2a-sdk JSON-RPC routes call this to materialise the context handed to
    executors. If the middleware already attached `request.state.auth`, we reuse
    it; otherwise we re-extract (useful for non-middleware test paths).

    We also expose the incoming headers dict at `state["headers"]`. The SDK's
    version validator reads `A2A-Version` from there; some dispatcher helpers
    read additional request metadata the same way.
    """
    ctx = ServerCallContext()
    ctx.state["headers"] = dict(request.headers)
    auth: AuthContext | None = getattr(request.state, "auth", None)
    if auth is None:
        token = _extract_bearer(request.headers.get("authorization"))
        if token:
            auth = AuthContext(kind="bearer", token=token)
    if auth is not None:
        ctx.state[AUTH_STATE_KEY] = auth
    return ctx


class BearerContextBuilder(ServerCallContextBuilder):
    """Plug into `create_jsonrpc_routes(..., context_builder=BearerContextBuilder())`."""

    def build(self, request: Request) -> ServerCallContext:
        return build_server_call_context(request)
