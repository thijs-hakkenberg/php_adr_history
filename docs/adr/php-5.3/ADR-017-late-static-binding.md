# ADR-017: Use late static binding (static::) for inheritable factory methods

- **Date:** 2009
- **PHP Version:** 5.3
- **Status:** Accepted

## Context

PHP 5.3 introduced `static::` to resolve the called class at runtime, not the class where the method is defined. `self::` always refers to the declaring class, making factory methods and fluent builders on base classes create the wrong type when called on subclasses.

## Decision

Use `static::class` in factory methods, named constructors, and fluent builder `return new static()` patterns so subclasses inherit correct instantiation. Reserve `self::` for cases where the declaring class is always the intended class (e.g., singleton registries).

## Consequences

**Positive:**
- Fluent APIs and factory methods work correctly in subclasses without requiring an override in each child class
- Named constructors on base classes return the correct concrete type automatically

**Negative / Trade-offs:**
- Late static binding is a subtle concept that is easy to misapply
- Misuse in complex inheritance hierarchies can cause unexpected class resolution that is difficult to trace
