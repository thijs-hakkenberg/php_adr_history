# ADR-060: Use DNF types for complex union-of-intersection type constraints

- **Date:** 2022
- **PHP Version:** 8.2
- **Status:** Accepted

## Context

PHP 8.0 added union types (A|B). PHP 8.1 added intersection types (A&B). PHP 8.2 introduced Disjunctive Normal Form (DNF) types, combining both: `(A&B)|C`. This allows expressing "must implement both A and B, or alternatively be of type C." Before PHP 8.2, this required `mixed` or a custom interface wrapping A and B.

## Decision

Use DNF types when a parameter or return type is genuinely a union of intersections: `(Iterator&Countable)|array`, `(Stringable&JsonSerializable)|string`. Apply DNF types at service boundaries where multiple type flavours are legitimately expected. Prefer a dedicated interface when the combination is a stable domain concept.

## Consequences

**Positive:**
- Precise complex type constraints without ad-hoc interfaces
- Engine-enforced

**Negative / Trade-offs:**
- DNF types increase signature complexity — if the type appears in many places, a named interface is cleaner
