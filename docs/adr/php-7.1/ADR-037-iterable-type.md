# ADR-037: Use iterable type hint for array/Traversable parameters

- **Date:** 2016
- **PHP Version:** 7.1
- **Status:** Accepted

## Context

Functions that iterate over collections often work equally well with arrays and Traversable objects (generators, iterators). Before PHP 7.1, these functions either used `array` (rejecting generators) or `\Traversable` (rejecting plain arrays) or `mixed` (losing all type safety). PHP 7.1 introduced `iterable` as a built-in pseudo-type covering both.

## Decision

Use `iterable` as the type hint for function parameters that are used only in `foreach` loops and not as arrays (no array_* functions, no `count()`). Return `iterable` from functions that may return either arrays or generators. Use `array` only when array-specific operations are needed.

## Consequences

**Positive:**
- Accepts both arrays and generators
- Enables lazy sequence consumers
- More flexible API

**Negative / Trade-offs:**
- `iterable` cannot be used with array functions
- `is_iterable()` needed for runtime checks
- Return type `iterable` loses specificity
