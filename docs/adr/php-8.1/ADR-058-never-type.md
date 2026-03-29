# ADR-058: Use never return type for methods that always throw or exit

- **Date:** 2021
- **PHP Version:** 8.1
- **Status:** Accepted

## Context

PHP 8.1 introduced the `never` return type, indicating that a function never returns normally — it always throws an exception, calls `exit()`, or enters an infinite loop. Before this, functions like `function notImplemented(): void { throw new \RuntimeException(); }` were typed as `void`, misleading callers and static analysers into thinking the function might return normally.

## Decision

Declare `: never` on any function that unconditionally throws an exception (`throw new NotImplementedException()`), calls `exit()`/`die()`, or runs an infinite loop. This includes "abstract throwing" methods in base classes, assertion helpers, and `assertNonNull()` style utilities.

## Consequences

**Positive:**
- Static analysers use `never` to know the code after the call is unreachable, eliminating false "missing return" warnings

**Negative / Trade-offs:**
- Easy to confuse with `void`; `never` is stronger — it means the function definitively does not complete normally
