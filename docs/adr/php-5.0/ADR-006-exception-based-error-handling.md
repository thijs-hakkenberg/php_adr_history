# ADR-006: Use exception-based error handling over return codes

- **Date:** 2004
- **PHP Version:** 5.0
- **Status:** Accepted

## Context

PHP 4 propagated errors through return values (`false`, `-1`, `null`) and `trigger_error()`. Callers frequently ignored return values, leading to silent failures. PHP 5.0 introduced `try/catch/throw` with an `Exception` class hierarchy, enabling structured error propagation.

## Decision

Throw exceptions for error conditions that callers must handle. Extend `RuntimeException` or `LogicException` for domain-specific errors. Wrap legacy functions that return `false` on failure in thin adapters that throw. Use `set_exception_handler()` for top-level exception logging.

## Consequences

**Positive:**
- Errors cannot be silently ignored, stack traces aid debugging, clean separation of happy path from error path.

**Negative / Trade-offs:**
- Exceptions are slower than return codes for hot paths; must distinguish recoverable vs unrecoverable errors.
