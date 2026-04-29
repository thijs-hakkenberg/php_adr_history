# ADR-0001: Serverless target — Azure Functions Python v2

- Status: Accepted
- Date: 2026-04-29

## Context

The wrapper must run as serverless middleware exposing Alation AI agents through the A2A protocol. Candidate platforms were evaluated against: existing Ecolab footprint, Python runtime maturity, ASGI (Starlette) compatibility, cold-start behaviour, and operational cost model.

| Option | Python fit | ASGI support | Ecolab footprint | Verdict |
|---|---|---|---|---|
| Azure Functions Python v2 | 3.9–3.12 | `AsgiFunctionApp` wrapper is first-class | Primary cloud | ✅ Chosen |
| AWS Lambda + API Gateway | 3.9–3.13 | via Mangum / Lambda Web Adapter | Secondary | — |
| Google Cloud Run | any (container) | Native | Not in use | — |
| Cloudflare Workers | Python is a preview; no native async httpx | Poor | Not in use | ✗ |

## Decision

Build on Azure Functions Python programming model v2 with `AsgiFunctionApp` as the Starlette bridge. Target runtime Python 3.12.

## Consequences

- Positive: zero-friction deploy via `func azure functionapp publish`; Entra ID / APIM integration available for inbound auth; consumption-plan economics suit spiky agent workloads.
- Negative: **HTTP response timeout cap ~230 s on Consumption / Premium plans.** This constrains long-running agents (notably `deep_research_agent`). Mitigations deferred to ADR-0005.
- Negative: AsgiFunctionApp historically has some edge cases with streaming — verified in local smoke test before shipping each release.
