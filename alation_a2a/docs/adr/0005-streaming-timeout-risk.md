# ADR-0005: Streaming timeout risk on Azure Functions

- Status: Accepted for v1; mitigations listed for v2
- Date: 2026-04-29

## Context

A2A clients invoke agents via `message/stream` and consume a Server-Sent Events (SSE) stream. The Alation `deep_research_agent` in particular can take multiple minutes. Azure Functions HTTP-triggered functions have hard response-length limits:

- Consumption plan: **230 s** before the frontload terminates the connection.
- Premium / Dedicated plan: same default, configurable up to 600 s via `functionTimeout`.
- Flex Consumption plan: longer limits (up to 15 minutes at time of writing).

## Decision

For v1, accept the 230 s cap. Document the risk. Do not engineer around it.

## Consequences

- Long-running agents may hit the cap. The caller receives a truncated stream and a transport error.
- Mitigation options ranked by effort:
  1. **Deploy on Flex Consumption plan** — minimal code change, higher execution budget, slightly different cold-start characteristics.
  2. **Use `message/send` (non-streaming)** for long-running agents — the caller polls `tasks/get` until completion. No stream to time out, but each agent call consumes a full Function execution slot.
  3. **A2A push-notification mode (`pushNotificationConfig`)** — the middleware accepts a webhook URL, returns immediately, and pushes events to the webhook as they arrive. Decouples streaming duration from the Function's HTTP timeout.
  4. **Durable Functions orchestration** — the middleware enqueues work on a Durable orchestration that outlives any single HTTP request. Most invasive; best for pipelines where Alation agents chain with other work.

v2 should implement option 3 for `deep_research_agent` specifically and keep v1's streaming mode for the others.
