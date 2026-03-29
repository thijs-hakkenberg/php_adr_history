# ADR-030: Use null coalescing operator ?? for null-fallback expressions

- **Date:** 2015
- **PHP Version:** 7.0
- **Status:** Accepted

## Context

PHP 5 code was littered with `isset($arr['key']) ? $arr['key'] : $default` — checking existence and providing a default in a ternary. PHP 7.0 introduced `??`, which evaluates the left side and returns it if non-null and set, otherwise returns the right side. This collapses a very common two-operation pattern into one operator.

## Decision

Replace `isset($x) ? $x : $default` with `$x ?? $default` throughout the codebase. Chain `??` for multiple fallback levels (`$a ?? $b ?? $c ?? 'default'`). Use with array access, nested objects, and configuration lookups.

## Consequences

**Positive:**
- More readable null-safe access
- Eliminates E_NOTICE from undefined index in ternary

**Negative / Trade-offs:**
- `??` does not distinguish between null and not-set — if an explicit null should be an error, use `isset()` explicitly
