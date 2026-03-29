# ADR-033: Use short list destructuring syntax for array unpacking

- **Date:** 2015
- **PHP Version:** 7.0
- **Status:** Accepted

## Context

PHP 5 had `list($a, $b) = $array` for array destructuring. PHP 7.1 introduced the short form `[$a, $b] = $array` (consistent with short array syntax). Additionally PHP 7.0 allowed `list()` with keys. The old `list()` syntax was verbose and inconsistent with PHP's general array syntax.

## Decision

Use `[$a, $b] = $array` for positional destructuring and `['key' => $val] = $array` for key-based destructuring. Prefer this over `$a = $array[0]; $b = $array[1]`. Use in `foreach` loops: `foreach ($pairs as [$key, $value])`.

## Consequences

**Positive:**
- More readable
- Consistent with array literal syntax

**Negative / Trade-offs:**
- Key-based destructuring is PHP 7.1+
- Skipping elements requires `[, $b]` which is less obvious
