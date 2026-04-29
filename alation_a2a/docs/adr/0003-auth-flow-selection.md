# ADR-0003: Auth flow — Bearer pass-through (Flow A)

- Status: Accepted for v1. Flows B and C documented for future consideration.
- Date: 2026-04-29

## Context

Alation is its own IdP-of-record for API access. The Alation SDK (`alation_ai_agent_sdk/api.py:30-32`) supports three `auth_method` values:

1. `service_account` — M2M OAuth2 client_credentials grant. No end-user identity.
2. `bearer_token` — caller supplies an Alation-issued `api_access_token`. Carries user identity.
3. `session` — cookie-based. Not useful for A2A callers.

Raw corporate-IdP tokens (Azure AD, Okta) are **not** accepted by Alation's API plane unless Alation Cloud has been configured as an OAuth resource in that IdP — a non-default integration. SSO'd users bootstrap an Alation refresh token once from the Alation UI after SSO login; the refresh token exchanges for short-lived `api_access_token`s at Alation's `/oauth/v2/token/` endpoint.

### Three flows considered

#### Flow A — Bearer pass-through (chosen)

```mermaid
sequenceDiagram
    actor U as End User
    participant B as Alation UI
    participant AO as Alation OAuth
    participant C as A2A Client App
    participant M as A2A Middleware
    participant A as Alation Agent API

    Note over U,B: One-time: SSO login → generate refresh_token
    C->>AO: refresh_token → api_access_token
    C->>M: A2A call, Authorization: Bearer api_access_token
    M->>A: Forward Bearer (trust-and-forward)
    A-->>M: SSE stream (user-scoped)
    M-->>C: A2A events
```

- SDK mode: `bearer_token`.
- The A2A **client** holds the refresh token and does the exchange. Middleware never sees the long-lived credential.
- User identity and permissions propagate end-to-end.

#### Flow B — Service-account pass-through (not implemented)

Caller supplies `X-Alation-Client-Id` / `X-Alation-Client-Secret` headers. Middleware does the client_credentials grant upstream. Simpler to adopt but loses user identity — all calls audit as the service account.

#### Flow C — Azure AD OBO (not implemented)

Caller supplies an Azure AD access token. Middleware performs on-behalf-of exchange to mint an Alation-scoped token. Requires Alation Cloud to be registered in the Ecolab Azure AD tenant as an OAuth resource — not currently the case per available information.

## Decision

Implement Flow A for v1. Capture Flow B and Flow C as first-class alternatives here so a future reviewer has the full decision tree.

The executor reads a single `AuthContext` object from `ServerCallContext.state["auth"]`. The middleware is the only component that knows how to build one. Adding Flow B (`AuthContext(kind="service_account", ...)`) or Flow C (`AuthContext(kind="obo_exchanged_bearer", ...)`) requires only:

1. A new branch in `BearerMiddleware` (or a sibling middleware).
2. A new variant of `AuthContext`.

Zero changes to `executor.py` or `upstream.py`.

## Consequences

- Positive: preserves end-user identity; no long-lived secrets on the serverless surface; no Alation-side admin work required.
- Positive: AgentCard is self-describing via `SecurityScheme.http_auth_security_scheme.scheme = "bearer"`.
- Negative: A2A clients must have already bootstrapped an Alation refresh token (out-of-band, one-time per user). Document this clearly in the README.
- Negative: tokens are short-lived; a call taking longer than the token's lifetime can fail mid-stream. Alation's refresh windows are sufficient for a single call (~1 h default), but long-running streams on the edge of expiry are a known risk.
