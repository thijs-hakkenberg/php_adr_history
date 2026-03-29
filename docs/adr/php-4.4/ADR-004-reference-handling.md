# ADR-004: Avoid returning references to temporary variables

- **Date:** 2005
- **PHP Version:** 4.4
- **Status:** Accepted

## Context

PHP 4.3 and earlier silently allowed returning references to temporary or non-variable expressions. PHP 4.4 introduced strict reference handling that generates `E_NOTICE` when code attempts to return a reference to a non-variable (e.g., `return &someFunction()`). Many legacy codebases triggered this notice unknowingly.

## Decision

Audit all functions using `&` return syntax. Remove `&` from return declarations and call sites where the referenced value is a temporary. Only use pass-by-reference when the caller genuinely needs to modify the original variable.

## Consequences

**Positive:**
- Eliminates E_NOTICE noise, prevents subtle aliasing bugs, prepares code for PHP 5 which enforces this strictly.

**Negative / Trade-offs:**
- Requires careful audit of call sites; removing `&` may change behaviour where callers relied on reference semantics.
