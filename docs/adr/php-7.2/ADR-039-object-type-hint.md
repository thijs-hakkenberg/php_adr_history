# ADR-039: Use object type hint for generic object parameters

- **Date:** 2017
- **PHP Version:** 7.2
- **Status:** Accepted

## Context

PHP 7.2 added `object` as a type hint for parameters and return values, meaning "any class instance." Before this, PHP had no way to require "some object" without specifying a class or interface — forcing the use of `mixed` and losing the guarantee that non-objects (arrays, scalars) are excluded.

## Decision

Use `object` where a function/method genuinely operates on any class instance without caring about the specific type (e.g., serializers, loggers that use reflection, event dispatchers). Prefer specific interfaces where the concrete type can be constrained, but use `object` over `mixed` when the constraint is simply "must be an object."

## Consequences

**Positive:**
- Excludes scalars and arrays, communicates intent
- Improves static analysis

**Negative / Trade-offs:**
- Does not constrain which class; consider whether an interface or abstract class better expresses the constraint
