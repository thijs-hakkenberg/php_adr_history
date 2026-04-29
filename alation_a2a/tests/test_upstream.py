"""Upstream Alation streaming client.

Alation returns SSE frames where each `data:` line contains a JSON event whose
`model_message.parts[].content` holds the *cumulative* agent response text.
The client's job is to emit only the *delta* since the previous frame so the
executor can forward text chunks to the A2A caller.
"""

from __future__ import annotations

import json

import httpx
import pytest
import respx

from alation_a2a.upstream import AlationStreamClient, UpstreamAuthError, UpstreamError


def _sse(events: list[dict]) -> bytes:
    lines = []
    for ev in events:
        lines.append(f"data: {json.dumps(ev)}")
        lines.append("")  # blank line separator
    return ("\n".join(lines) + "\n").encode()


def _cumulative_frame(text: str) -> dict:
    return {"model_message": {"parts": [{"part_kind": "text", "content": text}]}}


@respx.mock
@pytest.mark.asyncio
async def test_emits_text_deltas_in_order():
    base = "https://alation.example"
    slug = "catalog_context_search_agent"
    url = f"{base}/ai/api/v1/chats/agent/default/{slug}/stream"
    frames = _sse(
        [
            _cumulative_frame("Hello"),
            _cumulative_frame("Hello, world"),
            _cumulative_frame("Hello, world!"),
        ]
    )
    respx.post(url).mock(return_value=httpx.Response(200, content=frames))

    async with AlationStreamClient(base_url=base) as client:
        deltas = [
            d async for d in client.stream(slug, message="hi", bearer="tok")
        ]

    assert deltas == ["Hello", ", world", "!"]


@respx.mock
@pytest.mark.asyncio
async def test_ignores_non_data_lines_and_malformed_json():
    base = "https://alation.example"
    slug = "catalog_search_agent"
    url = f"{base}/ai/api/v1/chats/agent/default/{slug}/stream"
    raw = (
        b"event: ping\n"
        b"data: {bad json\n"
        b"\n"
        b"data: " + json.dumps(_cumulative_frame("ok")).encode() + b"\n"
        b"\n"
    )
    respx.post(url).mock(return_value=httpx.Response(200, content=raw))

    async with AlationStreamClient(base_url=base) as client:
        deltas = [
            d async for d in client.stream(slug, message="hi", bearer="tok")
        ]

    assert deltas == ["ok"]


@respx.mock
@pytest.mark.asyncio
async def test_skips_frames_with_no_text_part():
    base = "https://alation.example"
    slug = "curation_agent"
    url = f"{base}/ai/api/v1/chats/agent/default/{slug}/stream"
    frames = _sse(
        [
            {"model_message": {"parts": [{"part_kind": "tool_call", "name": "search"}]}},
            _cumulative_frame("Hello"),
        ]
    )
    respx.post(url).mock(return_value=httpx.Response(200, content=frames))

    async with AlationStreamClient(base_url=base) as client:
        deltas = [
            d async for d in client.stream(slug, message="hi", bearer="tok")
        ]

    assert deltas == ["Hello"]


@respx.mock
@pytest.mark.asyncio
async def test_401_raises_upstream_auth_error():
    base = "https://alation.example"
    slug = "bi_report_agent"
    url = f"{base}/ai/api/v1/chats/agent/default/{slug}/stream"
    respx.post(url).mock(return_value=httpx.Response(401, json={"error": "unauthorized"}))

    async with AlationStreamClient(base_url=base) as client:
        with pytest.raises(UpstreamAuthError):
            async for _ in client.stream(slug, message="hi", bearer="tok"):
                pass


@respx.mock
@pytest.mark.asyncio
async def test_500_raises_generic_upstream_error():
    base = "https://alation.example"
    slug = "query_flow_agent"
    url = f"{base}/ai/api/v1/chats/agent/default/{slug}/stream"
    respx.post(url).mock(return_value=httpx.Response(503, text="backend offline"))

    async with AlationStreamClient(base_url=base) as client:
        with pytest.raises(UpstreamError):
            async for _ in client.stream(slug, message="hi", bearer="tok"):
                pass


@respx.mock
@pytest.mark.asyncio
async def test_sends_bearer_and_message_body():
    base = "https://alation.example"
    slug = "deep_research_agent"
    url = f"{base}/ai/api/v1/chats/agent/default/{slug}/stream"
    route = respx.post(url).mock(
        return_value=httpx.Response(200, content=_sse([_cumulative_frame("ok")]))
    )

    async with AlationStreamClient(base_url=base) as client:
        _ = [d async for d in client.stream(slug, message="question?", bearer="my-token")]

    assert route.called
    sent = route.calls[0].request
    assert sent.headers["authorization"] == "Bearer my-token"
    assert sent.headers["accept"].startswith("text/event-stream")
    assert json.loads(sent.content) == {"message": "question?"}
