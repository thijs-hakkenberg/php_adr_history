# ADR-007: Enforce visibility (public/protected/private) on all class members

- **Date:** 2004
- **PHP Version:** 5.0
- **Status:** Accepted

## Context

PHP 4 had no access modifiers — all class members were effectively public. PHP 5.0 introduced `public`, `protected`, and `private` keywords. Without visibility enforcement, any code could directly access or mutate internal object state, making refactoring dangerous.

## Decision

Declare all class properties `private` by default. Expose state through explicit getter methods only when external access is required. Use `protected` for members intended for subclass use. Mark all methods with explicit visibility — never rely on the default.

## Consequences

**Positive:**
- Encapsulation enforced by the engine, internal implementation can change without breaking API contracts.

**Negative / Trade-offs:**
- Verbose for simple data structures; direct property access can be replaced with `__get`/`__set` but adds complexity.
