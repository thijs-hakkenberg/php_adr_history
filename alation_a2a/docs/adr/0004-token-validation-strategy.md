# ADR-0004: Token validation — trust-and-forward

- Status: Accepted
- Date: 2026-04-29

## Context

Given Flow A from ADR-0003, the middleware could either:

1. **Introspect** the Bearer token against Alation's token endpoint before invoking the upstream agent.
2. **Trust and forward** — check the header is well-formed, pass it straight through, let Alation reject if invalid.

## Decision

Trust-and-forward.

## Consequences

- Positive: removes one round-trip per A2A call (Alation's introspection endpoint adds 50–200 ms).
- Positive: Alation is the sole authority on its own tokens; no risk of drift between middleware validation and Alation's validation.
- Positive: simpler code — the middleware checks the header shape and delegates.
- Negative: an invalid Bearer surfaces as an error *after* the upstream call starts, not pre-flight. The executor maps upstream 401 into a `TaskState.TASK_STATE_AUTH_REQUIRED` A2A event so the failure is legible to the caller.
- Negative: the middleware cannot reject malicious tokens that would consume Alation's introspection-free validation budget. Accepted risk — inbound access to the Function is itself gated (APIM / Entra ID / network policy, TBD with platform team, see ADR-0001).
