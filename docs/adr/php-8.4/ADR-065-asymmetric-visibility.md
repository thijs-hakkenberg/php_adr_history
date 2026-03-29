# ADR-065: Use asymmetric visibility for properties with controlled write access

- **Date:** 2024
- **PHP Version:** 8.4
- **Status:** Accepted

## Context

PHP 8.4 introduced asymmetric property visibility: `public private(set) string $name` — publicly readable, privately writable. Before this, a property that should be widely readable but restricted in who can write to it required: a private property, a public getter method, and explicit setter control. This was the primary reason value object patterns used `readonly` even when mutation was legitimately needed internally.

## Decision

Use asymmetric visibility (`public protected(set)` or `public private(set)`) for entity properties that are publicly observable but should only be mutated through controlled methods (domain methods, not arbitrary external assignment). This replaces the "private property + getter" pattern where the getter does nothing but return the value.

## Consequences

**Positive:**
- Property-access syntax for reads
- Controlled write access
- No getter boilerplate

**Negative / Trade-offs:**
- PHP 8.4+ only
- `readonly` is more restrictive (write once) and often the better choice for truly immutable data
- Asymmetric visibility combined with property hooks can create complex property behaviour
