# ADR-044: Use null coalescing assignment ??= for lazy default initialisation

- **Date:** 2019
- **PHP Version:** 7.4
- **Status:** Accepted

## Context

PHP 7.4 added the null coalescing assignment operator `??=`. A common PHP pattern was `$cache[$key] = $cache[$key] ?? expensiveComputation()` — evaluate the left side twice. Or the even more verbose `if (!isset($cache[$key])) { $cache[$key] = ...; }`. `??=` assigns the right side only if the left side is null or unset, in a single operation.

## Decision

Use `$arr[$key] ??= computeDefault()` for lazy cache initialisation, `$config['option'] ??= $defaultValue` for configuration defaults, and `$this->cache ??= new Cache()` for lazy property initialisation. This is the idiomatic PHP pattern for memoisation.

## Consequences

**Positive:**
- One expression instead of two
- Avoids double evaluation
- Semantically clear

**Negative / Trade-offs:**
- Like `??`, does not distinguish null from not-set — if null should be an error condition, use explicit `isset()`
