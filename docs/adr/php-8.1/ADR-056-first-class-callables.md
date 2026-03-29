# ADR-056: Use first-class callable syntax for method references

- **Date:** 2021
- **PHP Version:** 8.1
- **Status:** Accepted

## Context

PHP 8.1 introduced first-class callable syntax: `strlen(...)` creates a `Closure` from `strlen`. Before this, converting a function or method to a callable required `Closure::fromCallable('strlen')` or `[$obj, 'method']` array syntax. These were verbose and not analysable by static tools (array callables were opaque to IDEs).

## Decision

Use `strlen(...)` and `$obj->method(...)` and `ClassName::staticMethod(...)` wherever a callable reference is needed (array_map callbacks, event handler registration, pipeline stages). This replaces string callables and array callables with proper `Closure` instances.

## Consequences

**Positive:**
- IDE-completable, static-analyser-friendly, refactoring-safe (renames propagate)
- Consistent `Closure` type

**Negative / Trade-offs:**
- PHP 8.1+ only
- Subtle difference from `strlen(...)` (creates closure) vs `strlen($arg)` (calls function) can confuse readers
