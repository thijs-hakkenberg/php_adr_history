# ADR-035: Declare void return type for side-effect-only methods

- **Date:** 2016
- **PHP Version:** 7.1
- **Status:** Accepted

## Context

PHP 7.0 required all declared return types to actually return a value. PHP 7.1 added `void` to the type system to explicitly declare that a method performs only side effects and returns nothing. Without `void`, callers could not distinguish intentional `return;` from a missing return without reading the method body.

## Decision

Add `: void` to all methods that perform side effects and intentionally return nothing (event handlers, setters, command methods in CQRS, persistence operations). A `void` method may use `return;` to exit early but must not return a value.

## Consequences

**Positive:**
- Documents that no return value should be used
- Static analysis enforces it
- Clarifies command/query separation

**Negative / Trade-offs:**
- None significant; `void` cannot be used as a variable type or nullable `?void`
