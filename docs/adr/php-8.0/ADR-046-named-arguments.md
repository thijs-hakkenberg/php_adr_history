# ADR-046: Use named arguments for clarity on functions with many parameters

- **Date:** 2020
- **PHP Version:** 8.0
- **Status:** Accepted

## Context

PHP 8.0 introduced named arguments, allowing callers to specify parameter names: `array_slice(array: $arr, offset: 2, length: 3, preserve_keys: true)`. Functions with many parameters or boolean flags (`htmlspecialchars($str, ENT_QUOTES, 'UTF-8', false)`) were notoriously hard to read — the meaning of each positional argument was invisible without checking the signature.

## Decision

Use named arguments for: built-in functions with many parameters where positional meaning is non-obvious, functions with boolean flag parameters, and skipping optional parameters to set a later one. Do not use named arguments as a general style — only where they improve clarity.

## Consequences

**Positive:**
- Self-documenting call sites
- Can skip optional parameters
- Arguments can be passed in any order

**Negative / Trade-offs:**
- Renaming a parameter is now a breaking change (was previously safe)
- Overuse creates verbose call sites
