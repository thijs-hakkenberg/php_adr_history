# ADR-016: Use closures and callables instead of create_function

- **Date:** 2009
- **PHP Version:** 5.3
- **Status:** Accepted

## Context

Before PHP 5.3, anonymous functions required `create_function()`, which `eval()`'d a string at runtime — slow, non-debuggable, and a security risk if any part of the string was user-influenced. PHP 5.3 introduced first-class closure syntax (`function() { ... }`) with `use` capture for lexical scope.

## Decision

Replace all `create_function()` calls with closure syntax. Use closures for callbacks passed to `array_map`, `usort`, event handlers, and similar. Capture outer variables explicitly via `use (&$var)` for mutation or `use ($var)` for copy.

## Consequences

**Positive:**
- Closures are debuggable and appear in stack traces with meaningful context
- The `Closure` type hint enables strict type checking on callable parameters
- Lexical scope capture via `use` is explicit, making variable dependencies visible

**Negative / Trade-offs:**
- Verbose `use` lists are required for closures that reference many outer variables
- `$this` binding inside closures requires `Closure::bind` in PHP 5.3; automatic `$this` capture was only added in PHP 5.4
