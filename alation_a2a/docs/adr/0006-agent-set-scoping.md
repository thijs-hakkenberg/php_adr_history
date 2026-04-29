# ADR-0006: v1 agent-set scope

- Status: Accepted
- Date: 2026-04-29

## Context

Alation exposes multiple agent slugs. They fall into two groups:

### Parameterless (take only a `message` payload)

- `catalog_context_search_agent`
- `catalog_search_agent`
- `curation_agent`
- `curation_automation_agent`
- `data_governance_metadata_assistant_agent`
- `data_marketplace_query_agent`
- `deep_research_agent`
- `signature_generator_agent`
- `bi_report_agent`
- `query_flow_agent`

### Parameterized (require `data_product_id`; some also require `agent_config_id`)

- `sql_query_agent`
- `charting_agent`
- `data_product_query_agent`
- `revise_data_product_agent`
- `data_product_question_manager_agent`

The parameterized group requires the caller to name a data product. This does not map cleanly to A2A's `message/send` with a free-form text body; it wants structured input.

## Decision

v1 exposes only the parameterless group (10 agents). Parameterized agents are deferred to v2.

## Consequences

- Positive: v1 has a uniform contract — every card accepts `{"message": "..."}` and nothing else.
- Positive: the registry (`src/alation_a2a/registry.py`) stays flat and readable.
- Negative: parameterized Alation behaviour is not reachable via A2A until v2.

v2 will likely:
- Add a second AgentSkill variant with `input_modes` including `application/json` and a JSON schema in `metadata` describing `data_product_id` / `agent_config_id`.
- Route a JSON message through an adapter that separates `message` text from the structured parameters before calling the upstream streaming endpoint.
- Keep parameterless agents exactly as-is.
