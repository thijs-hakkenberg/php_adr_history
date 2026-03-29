# ADR-031: Catch Throwable to handle both Error and Exception uniformly

- **Date:** 2015
- **PHP Version:** 7.0
- **Status:** Accepted

## Context

PHP 7.0 introduced the `Error` class hierarchy for engine-level errors (type errors, assertion failures, parse errors) that previously could not be caught. PHP now has two root exception hierarchies: `Exception` (user-thrown) and `Error` (engine-thrown), both implementing `Throwable`. A `catch (\Exception $e)` block silently misses `Error` instances.

## Decision

At application boundaries (top-level error handlers, middleware, test teardowns), catch `\Throwable` instead of `\Exception` to handle both hierarchies. Within domain logic, catch specific types. Use `set_exception_handler` and `set_error_handler` for uncaught cases.

## Consequences

**Positive:**
- No engine errors escape unhandled
- `TypeError` from strict types is catchable
- Consistent error logging

**Negative / Trade-offs:**
- Catching `Throwable` too broadly can mask programming errors that should crash
- Requires discipline to catch specific types in business logic
