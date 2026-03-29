# ADR-049: Use union types for flexible-but-bounded type contracts

- **Date:** 2020
- **PHP Version:** 8.0
- **Status:** Accepted

## Context

PHP 8.0 introduced union types (`int|string`, `Foo|Bar`), allowing a parameter or return value to declare multiple accepted types. Previously, multi-type parameters required `mixed` (losing all type information) or docblock `@param int|string`. Static analysers supported docblock unions, but the engine did not enforce them.

## Decision

Use union types to express genuinely multi-type values: `int|float` for numeric quantities, `string|Stringable` for text inputs, `ResponseInterface|string` for flexible return values. Do not use union types as a crutch to avoid designing a proper type — prefer a dedicated interface or value object when two types share a conceptual role.

## Consequences

**Positive:**
- Engine-enforced multi-type contracts
- Eliminates `mixed` overuse
- Self-documenting

**Negative / Trade-offs:**
- Wide union types (e.g., `int|string|array|null`) signal a poorly constrained API
- Callers must handle all type possibilities
