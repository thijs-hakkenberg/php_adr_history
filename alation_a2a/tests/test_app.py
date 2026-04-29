"""End-to-end: build_app produces a Starlette app with one mount per Alation agent."""

from __future__ import annotations

import json

import httpx
import pytest
import respx
from starlette.testclient import TestClient

from alation_a2a.app import build_app
from alation_a2a.registry import AGENTS


@pytest.fixture
def client() -> TestClient:
    app = build_app(alation_base_url="https://alation.example", public_base_url="http://test")
    return TestClient(app)


def test_agent_card_served_per_agent(client: TestClient):
    for slug in AGENTS:
        r = client.get(f"/agents/{slug}/.well-known/agent-card.json")
        assert r.status_code == 200, slug
        card = r.json()
        assert card["name"], slug
        assert card["description"], slug
        assert "skills" in card and len(card["skills"]) == 1
        assert card["skills"][0]["id"] == slug


def test_agent_card_endpoint_is_public_no_auth_required(client: TestClient):
    """Discovery URI must be reachable without a Bearer — A2A clients fetch it first."""
    r = client.get("/agents/catalog_context_search_agent/.well-known/agent-card.json")
    assert r.status_code == 200


def test_jsonrpc_endpoint_401_without_bearer(client: TestClient):
    body = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "SendMessage",
        "params": {
            "message": {
                "message_id": "m1",
                "role": "ROLE_USER",
                "parts": [{"text": "hi"}],
            }
        },
    }
    r = client.post("/agents/catalog_context_search_agent/", json=body)
    assert r.status_code == 401


@respx.mock
def test_jsonrpc_send_message_reaches_upstream_with_bearer(client: TestClient):
    base = "https://alation.example"
    slug = "catalog_context_search_agent"
    url = f"{base}/ai/api/v1/chats/agent/default/{slug}/stream"
    frames = _sse(
        [
            {"model_message": {"parts": [{"part_kind": "text", "content": "Hello"}]}},
            {"model_message": {"parts": [{"part_kind": "text", "content": "Hello world"}]}},
        ]
    )
    route = respx.post(url).mock(return_value=httpx.Response(200, content=frames))

    body = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "SendMessage",
        "params": {
            "message": {
                "message_id": "msg-1",
                "role": "ROLE_USER",
                "parts": [{"text": "what datasets?"}],
            }
        },
    }
    r = client.post(
        f"/agents/{slug}/",
        json=body,
        headers={"Authorization": "Bearer my-token", "A2A-Version": "1.0"},
    )
    assert r.status_code == 200, r.text
    assert "error" not in r.json(), r.text
    assert route.called
    sent = route.calls[0].request
    assert sent.headers["authorization"] == "Bearer my-token"


def _sse(events: list[dict]) -> bytes:
    lines = []
    for ev in events:
        lines.append(f"data: {json.dumps(ev)}")
        lines.append("")
    return ("\n".join(lines) + "\n").encode()
