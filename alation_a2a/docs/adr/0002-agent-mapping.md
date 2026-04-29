# ADR-0002: One A2A AgentCard per Alation agent

- Status: Accepted
- Date: 2026-04-29

## Context

Alation exposes ≥10 distinct agents (catalog search, deep research, curation, BI report, analytics/query flow, etc.). The A2A protocol lets us represent this in three ways:

1. **One card, many skills** — a single AgentCard at one well-known URI whose `skills[]` enumerates each Alation agent.
2. **One card per Alation agent** — N independently discoverable AgentCards at `/agents/<slug>/.well-known/agent-card.json`.
3. **Router agent** — a single AgentCard that internally decides which Alation agent to invoke.

## Decision

**Option 2: one AgentCard per Alation agent.** Each agent is mounted at `/agents/<slug>/` with its own card, JSON-RPC endpoint, security scheme declaration, and streaming capability flag.

Drivers:
- A2A discovery clients treat each card as a separable identity. Grouping 10 distinct behaviours under one card confuses the "what does this agent do?" UX.
- Independent versioning: if Alation renames or deprecates one slug, only one card changes.
- Blast radius: a bug in one executor path cannot corrupt another agent's state.
- Auth and rate-limiting can later be applied per-endpoint without a shared-path carve-out.

## Consequences

- Positive: clean 1:1 mapping; discovery URIs are self-documenting; per-agent policies are trivial.
- Negative: N well-known URIs to keep in sync with Alation's agent catalog. Registry (`src/alation_a2a/registry.py`) is the single source of truth to keep this cheap — adding an agent is one dict entry.
- Negative: callers targeting multiple Alation agents must resolve multiple cards. This is a standard A2A pattern, not a regression.
