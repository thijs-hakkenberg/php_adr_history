# ADR-024: Use finally blocks for guaranteed resource cleanup

- **Date:** 2013
- **PHP Version:** 5.5
- **Status:** Accepted

## Context

PHP 5.5 added `finally` to `try/catch` blocks. Before this, code that needed to run regardless of whether an exception was thrown (closing database connections, releasing locks, cleaning up temp files) had to be duplicated in every `catch` branch, which was error-prone and verbose. Exceptions thrown in `catch` could silently skip cleanup code.

## Decision

Use `finally` for all resource cleanup (database connections, file handles, locks, temporary files). Put the resource acquisition before `try`, use the resource inside `try`, and release it in `finally`. This guarantees cleanup even when exceptions are thrown or caught.

## Consequences

**Positive:**
- Cleanup code written once, executes on every code path including re-thrown exceptions.

**Negative / Trade-offs:**
- `finally` does NOT suppress exceptions (a common misunderstanding).
- A `return` inside `finally` can swallow exceptions, which is usually a bug.
