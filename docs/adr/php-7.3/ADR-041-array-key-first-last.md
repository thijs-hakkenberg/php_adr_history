# ADR-041: Use array_key_first() and array_key_last() instead of reset()/end()

- **Date:** 2018
- **PHP Version:** 7.3
- **Status:** Accepted

## Context

PHP 7.3 added `array_key_first()` and `array_key_last()`. The idiomatic PHP pattern for getting the first/last key of an array was `key(reset($array))` or `key(end($array))` — both of which mutate the array's internal pointer as a side effect. This was a hidden coupling that caused bugs when the same array was iterated concurrently.

## Decision

Use `array_key_first($arr)` and `array_key_last($arr)` wherever the first or last key of an array is needed. These functions do not mutate the array's internal pointer. Update existing `key(reset(...))` usages during normal maintenance.

## Consequences

**Positive:**
- No internal pointer mutation
- Semantically clear

**Negative / Trade-offs:**
- Returns `null` for empty arrays (must handle)
- PHP 7.2 and below do not have these functions
