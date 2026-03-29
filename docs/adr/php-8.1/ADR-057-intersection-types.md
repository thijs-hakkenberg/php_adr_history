# ADR-057: Use intersection types for precise multi-interface constraints

- **Date:** 2021
- **PHP Version:** 8.1
- **Status:** Accepted

## Context

PHP 8.0 added union types (A or B). PHP 8.1 added intersection types (`A&B`), meaning a value must satisfy all listed types simultaneously. This is needed when a function requires a parameter to implement multiple interfaces — previously forcing `mixed` or a dedicated combined interface.

## Decision

Use intersection types when a function genuinely requires a value to implement multiple independent interfaces: `function process(Countable&Iterator $items)`. Do not use them as a substitute for designing a proper combined interface when the combination has semantic meaning beyond the technical constraint.

## Consequences

**Positive:**
- Precise multi-interface constraints without creating a combined interface
- Self-documenting

**Negative / Trade-offs:**
- PHP 8.2 introduced DNF types for union-of-intersections; PHP 8.1 intersection types cannot be mixed with union types in the same declaration
