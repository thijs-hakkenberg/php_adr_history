# ADR-054: Use readonly properties to enforce value-object immutability

- **Date:** 2021
- **PHP Version:** 8.1
- **Status:** Accepted

## Context

PHP 8.1 introduced `readonly` for class properties. A `readonly` property can be assigned exactly once (in the constructor) and never mutated afterwards. Before this, "immutable" value objects required private properties with only getter methods and no setters — a documentation convention the engine did not enforce.

## Decision

Mark all value object, DTO, and command/event properties as `readonly`. Combine with constructor promotion: `public function __construct(public readonly string $name, ...)`. For "clone with change" patterns, use `clone` and assign in the clone (PHP 8.4 makes this cleaner with `clone with`).

## Consequences

**Positive:**
- Engine-enforced immutability, no accidental mutation
- Self-documenting design intent

**Negative / Trade-offs:**
- Typed and declared properties only (`mixed` readonly needs careful handling); cannot use `readonly` with untyped properties (PHP 8.1)
- Cloning to modify requires verbose workarounds pre-8.4
