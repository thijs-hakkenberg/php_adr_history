"""Agent registry — single source of truth for v1's Alation agent catalog.

Adding a new parameterless agent = one entry in `AGENTS`.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from a2a.types import (
    AgentCapabilities,
    AgentCard,
    AgentInterface,
    AgentSkill,
    HTTPAuthSecurityScheme,
    SecurityRequirement,
    SecurityScheme,
    StringList,
)

BEARER_SCHEME_NAME = "alationBearer"
PROTOCOL_BINDING_JSONRPC = "JSONRPC"
PROTOCOL_VERSION = "1.0"
DEFAULT_INPUT_MODES = ["text/plain"]
DEFAULT_OUTPUT_MODES = ["text/plain"]


@dataclass(frozen=True)
class AgentDescriptor:
    slug: str
    name: str
    description: str
    skill_tags: tuple[str, ...] = field(default_factory=tuple)
    examples: tuple[str, ...] = field(default_factory=tuple)


AGENTS: dict[str, AgentDescriptor] = {
    "catalog_context_search_agent": AgentDescriptor(
        slug="catalog_context_search_agent",
        name="Alation Catalog Context Search",
        description=(
            "Answers complex catalog questions by retrieving and synthesising metadata "
            "across Alation's data catalog."
        ),
        skill_tags=("catalog", "search", "context"),
        examples=(
            "What datasets do we have for customer churn?",
            "Which tables contain PII for the EU region?",
        ),
    ),
    "catalog_search_agent": AgentDescriptor(
        slug="catalog_search_agent",
        name="Alation Catalog Search",
        description="Searches the Alation catalog for objects matching a natural-language query.",
        skill_tags=("catalog", "search"),
        examples=("Find tables related to sales pipeline.",),
    ),
    "curation_agent": AgentDescriptor(
        slug="curation_agent",
        name="Alation Curation",
        description="Curates catalog objects — suggests titles, descriptions, stewards, and tags.",
        skill_tags=("curation", "metadata"),
        examples=("Curate the `orders` table.",),
    ),
    "curation_automation_agent": AgentDescriptor(
        slug="curation_automation_agent",
        name="Alation Curation Automation",
        description="Generates catalog metadata automatically in bulk.",
        skill_tags=("curation", "automation"),
        examples=("Generate descriptions for all tables in the `sales` schema.",),
    ),
    "data_governance_metadata_assistant_agent": AgentDescriptor(
        slug="data_governance_metadata_assistant_agent",
        name="Alation Governance Metadata Assistant",
        description="Generates data-governance metadata (classifications, policies, lineage notes).",
        skill_tags=("governance", "metadata"),
        examples=("Classify this dataset for GDPR.",),
    ),
    "data_marketplace_query_agent": AgentDescriptor(
        slug="data_marketplace_query_agent",
        name="Alation Data Marketplace Query",
        description="Queries the Alation Data Marketplace for published data products.",
        skill_tags=("marketplace", "data-product"),
        examples=("Show data products related to supply-chain.",),
    ),
    "deep_research_agent": AgentDescriptor(
        slug="deep_research_agent",
        name="Alation Deep Research",
        description=(
            "Decomposes and solves complex multi-step analytics requests against the catalog. "
            "Runs can take several minutes."
        ),
        skill_tags=("research", "analytics", "long-running"),
        examples=(
            "Analyse our customer-360 coverage across regions and recommend gaps to close.",
        ),
    ),
    "signature_generator_agent": AgentDescriptor(
        slug="signature_generator_agent",
        name="Alation Signature Generator",
        description="Generates optimised catalog-retrieval signatures for downstream agents.",
        skill_tags=("catalog", "signature"),
        examples=("Generate a signature for customer-related tables in the US warehouse.",),
    ),
    "bi_report_agent": AgentDescriptor(
        slug="bi_report_agent",
        name="Alation BI Report Search",
        description="Searches BI dashboards and reports indexed in Alation.",
        skill_tags=("bi", "dashboard", "report"),
        examples=("Find dashboards about inventory turnover.",),
    ),
    "query_flow_agent": AgentDescriptor(
        slug="query_flow_agent",
        name="Alation Analytics (Query Flow)",
        description=(
            "End-to-end analytics: natural-language question → catalog search → SQL → result + chart."
        ),
        skill_tags=("analytics", "sql", "charting"),
        examples=("Show me monthly revenue by region for the last year.",),
    ),
}


def _bearer_security_scheme() -> SecurityScheme:
    return SecurityScheme(
        http_auth_security_scheme=HTTPAuthSecurityScheme(
            scheme="bearer",
            bearer_format="AlationApiAccessToken",
            description=(
                "Alation-issued api_access_token obtained by exchanging a user refresh token "
                "against /integration/v1/createAPIAccessToken/. See docs/adr/0003."
            ),
        )
    )


def build_agent_card(slug: str, *, base_url: str) -> AgentCard:
    """Build an A2A AgentCard for a given Alation agent slug.

    `base_url` is the URL where this agent's JSON-RPC endpoint is reachable
    (e.g. `https://host/agents/catalog_context_search_agent`).
    """
    descriptor = AGENTS[slug]
    card = AgentCard(
        name=descriptor.name,
        description=descriptor.description,
        version="0.1.0",
        default_input_modes=DEFAULT_INPUT_MODES,
        default_output_modes=DEFAULT_OUTPUT_MODES,
    )
    card.capabilities.CopyFrom(
        AgentCapabilities(streaming=True, push_notifications=False)
    )
    card.supported_interfaces.append(
        AgentInterface(
            url=base_url,
            protocol_binding=PROTOCOL_BINDING_JSONRPC,
            protocol_version=PROTOCOL_VERSION,
        )
    )
    card.skills.append(
        AgentSkill(
            id=descriptor.slug,
            name=descriptor.name,
            description=descriptor.description,
            tags=list(descriptor.skill_tags),
            examples=list(descriptor.examples),
            input_modes=DEFAULT_INPUT_MODES,
            output_modes=DEFAULT_OUTPUT_MODES,
        )
    )
    card.security_schemes[BEARER_SCHEME_NAME].CopyFrom(_bearer_security_scheme())
    card.security_requirements.append(
        SecurityRequirement(
            schemes={BEARER_SCHEME_NAME: StringList(list=[])},
        )
    )
    return card
