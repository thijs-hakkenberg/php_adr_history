"""Async streaming client for Alation's agent chat endpoint.

Alation returns SSE with `data: {...}` frames. Each frame's
`model_message.parts[].content` is the *cumulative* agent text. We yield only
the delta since the previous frame so the A2A executor can forward incremental
chunks to the caller.

The client is auth-agnostic: it takes an opaque Bearer string. Upstream returns
401 → `UpstreamAuthError`; anything else non-2xx → `UpstreamError`.
"""

from __future__ import annotations

import json
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Self

import httpx


class UpstreamError(Exception):
    """Generic upstream failure (non-2xx, network, parse)."""


class UpstreamAuthError(UpstreamError):
    """Upstream rejected the Bearer token (401/403)."""


def _stream_url(base_url: str, slug: str) -> str:
    return f"{base_url.rstrip('/')}/ai/api/v1/chats/agent/default/{slug}/stream"


class AlationStreamClient:
    """Context-managed async client around an `httpx.AsyncClient`.

    Usage::

        async with AlationStreamClient(base_url="https://ecolab.alationcloud.com") as c:
            async for delta in c.stream(slug, message="...", bearer="..."):
                print(delta, end="")
    """

    def __init__(self, base_url: str, *, timeout_seconds: float = 300.0) -> None:
        self._base_url = base_url
        self._timeout_seconds = timeout_seconds
        self._client: httpx.AsyncClient | None = None

    async def __aenter__(self) -> Self:
        self._client = httpx.AsyncClient(timeout=self._timeout_seconds)
        return self

    async def __aexit__(self, *exc: object) -> None:
        if self._client is not None:
            await self._client.aclose()
            self._client = None

    @asynccontextmanager
    async def _ephemeral_client(self) -> AsyncIterator[httpx.AsyncClient]:
        if self._client is not None:
            yield self._client
            return
        async with httpx.AsyncClient(timeout=self._timeout_seconds) as c:
            yield c

    async def stream(
        self,
        slug: str,
        *,
        message: str,
        bearer: str,
    ) -> AsyncIterator[str]:
        """Yield text deltas (not cumulative text) from the Alation agent."""
        url = _stream_url(self._base_url, slug)
        headers = {
            "Authorization": f"Bearer {bearer}",
            "Accept": "text/event-stream",
            "Content-Type": "application/json",
        }
        payload = {"message": message}

        async with self._ephemeral_client() as client:
            async with client.stream("POST", url, headers=headers, json=payload) as resp:
                if resp.status_code in (401, 403):
                    # Drain body so the underlying connection can be reused/closed cleanly.
                    await resp.aread()
                    raise UpstreamAuthError(
                        f"Alation rejected the bearer token (status {resp.status_code})"
                    )
                if resp.status_code >= 400:
                    body = await resp.aread()
                    raise UpstreamError(
                        f"Upstream error {resp.status_code}: {body[:200]!r}"
                    )

                prev_text = ""
                async for line in resp.aiter_lines():
                    if not line or not line.startswith("data:"):
                        continue
                    try:
                        event = json.loads(line[len("data:") :].strip())
                    except json.JSONDecodeError:
                        continue
                    text = _extract_text(event)
                    if text is None:
                        continue
                    if text.startswith(prev_text):
                        delta = text[len(prev_text) :]
                    else:
                        # Non-cumulative or reset — emit as-is.
                        delta = text
                    if delta:
                        yield delta
                    prev_text = text


def _extract_text(event: dict) -> str | None:
    parts = event.get("model_message", {}).get("parts", [])
    for part in parts:
        if part.get("part_kind") == "text":
            content = part.get("content")
            if isinstance(content, str):
                return content
    return None
