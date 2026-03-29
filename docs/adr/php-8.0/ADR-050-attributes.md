# ADR-050: Use PHP 8 attributes instead of docblock annotations for metadata

- **Date:** 2020
- **PHP Version:** 8.0
- **Status:** Accepted

## Context

Before PHP 8.0, metadata on classes and methods was expressed via docblock annotations (`@Route`, `@ORM\Column`, `@Inject`) parsed by libraries using reflection on comment strings. This was fragile (a typo was silently ignored), not validated by the engine, and had no IDE support without plugins. PHP 8.0 introduced first-class `#[Attribute]` syntax parsed by the engine via the Reflection API.

## Decision

Use PHP 8 attributes for all metadata that was previously expressed as docblock annotations: routing, ORM mapping, validation constraints, DI configuration, serialisation hints. Implement custom attributes using `#[\Attribute]` on a dedicated class.

## Consequences

**Positive:**
- Engine-validated
- IDE-autocompletable
- No string parsing at runtime
- Type-safe attribute arguments

**Negative / Trade-offs:**
- Requires PHP 8.0+
- Framework/library support lagged on release
- Attributes are not readable without Reflection API
