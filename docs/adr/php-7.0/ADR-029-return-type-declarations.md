# ADR-029: Add return type declarations to all functions and methods

- **Date:** 2015
- **PHP Version:** 7.0
- **Status:** Accepted

## Context

PHP 7.0 added return type declarations (`function foo(): string`). Before this, return types were documented only in docblocks — unenforced and often wrong. IDEs and static analysers relied on docblock guessing. Callers couldn't know what a function returned without reading its body or documentation.

## Decision

Add return type declarations to all functions and methods. Start with the most-called public API surfaces. Use `void` for methods with no return value. Progressively add types during refactoring. Combine with `strict_types=1` so the engine enforces types at runtime as well.

## Consequences

**Positive:**
- Engine-enforced contracts
- Dramatically improved static analysis
- Self-documenting APIs

**Negative / Trade-offs:**
- Adds verbosity
- Requires careful handling of nullable returns (use `?Type` from PHP 7.1)
- Legacy codebases need incremental migration
