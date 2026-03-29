# ADR-027: Use constant expressions in const declarations

- **Date:** 2014
- **PHP Version:** 5.6
- **Status:** Accepted

## Context

PHP 5.6 allowed `const` to use scalar expressions involving other constants: `const TIMEOUT = BASE_TIMEOUT * 2`. Previously, `define()` was needed for anything beyond a literal, or expressions had to be evaluated at runtime. Class constants were limited to literals, making related constant families verbose to maintain.

## Decision

Use `const` (not `define()`) for all application constants. Group related constants in a dedicated class or interface as class constants. Use constant expressions to express relationships between constants rather than repeating magic numbers.

## Consequences

**Positive:**
- Relationships between constants are explicit and checked at compile time.
- Grouped constants are namespaced.

**Negative / Trade-offs:**
- Class constants require the class to be loaded.
- `define()` is still needed for runtime-conditional constants.
