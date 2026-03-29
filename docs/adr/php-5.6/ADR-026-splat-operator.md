# ADR-026: Use splat operator for argument unpacking in function calls

- **Date:** 2014
- **PHP Version:** 5.6
- **Status:** Accepted

## Context

PHP 5.6 introduced `...` (splat) as an argument unpacking operator in function calls: `$fn(...$args)`. Prior to this, passing an array as individual arguments required `call_user_func_array()`, a verbose and slower workaround that obscured intent and broke IDE analysis.

## Decision

Use the splat operator (`$fn(...$args)`) to unpack arrays into positional arguments. Prefer it over `call_user_func_array()` for all new code. Combine with variadic parameters for forwarding argument lists.

## Consequences

**Positive:**
- Cleaner syntax, IDE-analysable, faster than `call_user_func_array`.

**Negative / Trade-offs:**
- Unpacking associative arrays (string keys) requires PHP 8.1+.
- Positional splat only in PHP 5.6-8.0.
