"""Bearer auth middleware — extracts the Alation token into ServerCallContext.state."""

from __future__ import annotations

import pytest
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from alation_a2a.auth import (
    AUTH_STATE_KEY,
    AuthContext,
    BearerAuthMiddleware,
    build_server_call_context,
)


def _echo_auth(request: Request) -> JSONResponse:
    auth = request.state.auth if hasattr(request.state, "auth") else None
    return JSONResponse(
        {
            "has_auth": auth is not None,
            "kind": auth.kind if auth else None,
            "token_len": len(auth.token) if auth else 0,
        }
    )


@pytest.fixture
def client():
    app = Starlette(routes=[Route("/echo", _echo_auth, methods=["POST", "GET"])])
    app.add_middleware(BearerAuthMiddleware)
    return TestClient(app)


def test_missing_header_returns_401(client: TestClient):
    r = client.post("/echo")
    assert r.status_code == 401
    body = r.json()
    assert "error" in body


def test_non_bearer_scheme_returns_401(client: TestClient):
    r = client.post("/echo", headers={"Authorization": "Basic dXNlcjpwYXNz"})
    assert r.status_code == 401


def test_empty_bearer_returns_401(client: TestClient):
    r = client.post("/echo", headers={"Authorization": "Bearer "})
    assert r.status_code == 401


def test_valid_bearer_populates_request_state(client: TestClient):
    r = client.post("/echo", headers={"Authorization": "Bearer abc123"})
    assert r.status_code == 200
    body = r.json()
    assert body["has_auth"] is True
    assert body["kind"] == "bearer"
    assert body["token_len"] == 6


def test_server_call_context_builder_propagates_auth():
    """`build_server_call_context` is the seam a2a-sdk calls to materialise the context."""
    scope = {
        "type": "http",
        "headers": [(b"authorization", b"Bearer xyz")],
        "method": "POST",
        "path": "/",
    }
    request = Request(scope)  # no receive/send needed for header access
    ctx = build_server_call_context(request)
    assert AUTH_STATE_KEY in ctx.state
    auth: AuthContext = ctx.state[AUTH_STATE_KEY]
    assert auth.kind == "bearer"
    assert auth.token == "xyz"


def test_server_call_context_builder_missing_header_has_no_auth():
    scope = {"type": "http", "headers": [], "method": "POST", "path": "/"}
    request = Request(scope)
    ctx = build_server_call_context(request)
    assert AUTH_STATE_KEY not in ctx.state


def test_auth_context_is_frozen():
    """Downstream code must not mutate the token after extraction."""
    auth = AuthContext(kind="bearer", token="abc")
    with pytest.raises(Exception):  # noqa: B017 — dataclass raises FrozenInstanceError
        auth.token = "def"  # type: ignore[misc]
