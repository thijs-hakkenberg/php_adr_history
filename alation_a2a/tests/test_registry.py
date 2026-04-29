"""Registry is the single source of truth for the agent catalog."""

from __future__ import annotations

import pytest

from alation_a2a.registry import AGENTS, AgentDescriptor, build_agent_card


EXPECTED_SLUGS = {
    "catalog_context_search_agent",
    "catalog_search_agent",
    "curation_agent",
    "curation_automation_agent",
    "data_governance_metadata_assistant_agent",
    "data_marketplace_query_agent",
    "deep_research_agent",
    "signature_generator_agent",
    "bi_report_agent",
    "query_flow_agent",
}


def test_registry_covers_all_v1_agents():
    assert set(AGENTS.keys()) == EXPECTED_SLUGS


def test_every_descriptor_is_well_formed():
    for slug, descriptor in AGENTS.items():
        assert isinstance(descriptor, AgentDescriptor)
        assert descriptor.slug == slug
        assert descriptor.name, f"{slug} has empty display name"
        assert descriptor.description, f"{slug} has empty description"
        assert descriptor.skill_tags, f"{slug} has no skill tags"


@pytest.mark.parametrize("slug", sorted(EXPECTED_SLUGS))
def test_agent_card_is_streaming_and_bearer_secured(slug: str):
    card = build_agent_card(slug, base_url="https://example.invalid/agents/" + slug)
    assert card.capabilities.streaming is True
    assert card.name
    assert card.description
    assert card.default_input_modes, "card must declare input modes"
    assert card.default_output_modes, "card must declare output modes"
    # Exactly one skill, id matches slug.
    assert len(card.skills) == 1
    skill = card.skills[0]
    assert skill.id == slug
    # Bearer security scheme declared.
    assert "alationBearer" in card.security_schemes
    scheme = card.security_schemes["alationBearer"]
    assert scheme.http_auth_security_scheme.scheme == "bearer"
    # Card declares a JSON-RPC interface pointing at the given base URL.
    assert any(i.url == f"https://example.invalid/agents/{slug}" for i in card.supported_interfaces)


def test_build_agent_card_rejects_unknown_slug():
    with pytest.raises(KeyError):
        build_agent_card("not_an_agent", base_url="https://x")
