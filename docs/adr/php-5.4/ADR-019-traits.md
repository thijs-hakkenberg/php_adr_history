# ADR-019: Use traits for horizontal cross-cutting concerns

- **Date:** 2012
- **PHP Version:** 5.4
- **Status:** Accepted

## Context

PHP supports single inheritance, which forces cross-cutting concerns (logging, timestamping, soft-delete) into base classes or external helpers. PHP 5.4 introduced traits as a code-reuse mechanism that injects methods and properties into a class without inheritance. Traits fill the gap between single inheritance and multiple inheritance.

## Decision

Use traits for behaviour that is truly cross-cutting and cannot be expressed via composition or a single inheritance chain (e.g., `HasTimestamps`, `SoftDeletable`, `HasUuid`). Traits should be stateless or carry only properties directly tied to their behaviour. Do not use traits as a dumping ground for shared utility functions — use service objects or helper classes for those.

## Consequences

**Positive:**
- Avoids deep inheritance hierarchies, keeps classes small.

**Negative / Trade-offs:**
- Traits are invisible in class signatures (hard to discover).
- Method conflicts require explicit resolution.
- Traits with properties tightly couple the host class to the trait's state.
