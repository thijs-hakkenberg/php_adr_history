# ADR-059: Use readonly class for fully immutable value objects

- **Date:** 2022
- **PHP Version:** 8.2
- **Status:** Accepted

## Context

PHP 8.1 introduced `readonly` per-property. Marking every property `readonly` in a value object was verbose and easy to forget for new properties. PHP 8.2 introduced `readonly class`, which makes ALL properties of the class implicitly `readonly`. This creates a class-level immutability guarantee.

## Decision

Declare value objects, DTOs, commands, events, and any class where all properties are set in the constructor and never mutated as `readonly class`. This is more robust than per-property `readonly` since new properties added later are automatically readonly.

## Consequences

**Positive:**
- All properties guaranteed immutable without per-property annotation
- Self-documenting; new properties inherit immutability

**Negative / Trade-offs:**
- The entire class becomes readonly — if even one property needs to be mutable, `readonly class` cannot be used
- Dynamic properties are forbidden in readonly classes
