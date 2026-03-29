# ADR-066: Use array_find() and array_find_key() over array_filter + reset idiom

- **Date:** 2024
- **PHP Version:** 8.4
- **Status:** Accepted

## Context

PHP 8.4 added `array_find($arr, $callback)` and `array_find_key($arr, $callback)`. The canonical pre-8.4 pattern for finding the first element matching a predicate was `$result = reset(array_filter($arr, fn($x) => $x > 10))` — which filtered the entire array, built a new array, then returned the first element. This was O(n) extra allocation for what should be a short-circuit search.

## Decision

Use `array_find($arr, $predicate)` when searching for the first element matching a condition. Use `array_find_key()` when the key is needed. Both short-circuit on the first match. Replace all `reset(array_filter(...))` patterns with `array_find()` during PHP 8.4 migrations.

## Consequences

**Positive:**
- O(1) allocation (short-circuits)
- Semantically clear intent
- Returns `null` for not-found (no ambiguity between "not found" and "found false")

**Negative / Trade-offs:**
- PHP 8.4+ only
- `array_find` returns `null` for not found — cannot distinguish "element is null" from "not found" without also checking `array_find_key`
