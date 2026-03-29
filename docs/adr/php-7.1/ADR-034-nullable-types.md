# ADR-034: Use nullable types ?Type instead of mixed-or-null patterns

- **Date:** 2016
- **PHP Version:** 7.1
- **Status:** Accepted

## Context

PHP 7.0 required type declarations to match the declared type exactly. To allow null, developers either used `mixed` (losing all type information) or documented it in docblocks. PHP 7.1 introduced `?Type` syntax meaning "this Type or null". This made nullable parameters and return types first-class language constructs.

## Decision

Use `?Type` for any parameter or return value that can legitimately be null. Distinguish `?string` (present or absent) from `string` (always present). Return `null` only when null carries semantic meaning (not found, not applicable) — not as a lazy default.

## Consequences

**Positive:**
- Null safety expressed in the type system
- Static analysers can track null flows

**Negative / Trade-offs:**
- Easy to overuse — nullable types propagate null checks everywhere
- Consider `Optional` value objects or exceptions for the "not found" case instead
