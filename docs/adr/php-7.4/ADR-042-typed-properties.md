# ADR-042: Add type declarations to all class properties

- **Date:** 2019
- **PHP Version:** 7.4
- **Status:** Accepted

## Context

PHP 7.4 introduced typed class properties (`private string $name`). Before this, property types existed only in docblocks — unenforced. A property could be initialised as one type and silently overwritten with another. This was a significant source of subtle runtime bugs and made static analysis unreliable, because analysers had to infer types from constructors and setters.

## Decision

Add type declarations to all class properties in new code. Properties must be initialised before access (PHP throws a TypeError otherwise), so use constructor injection or `?Type` for optional properties. Combine with `readonly` (PHP 8.1) or private setters for immutability. Migrate legacy code incrementally.

## Consequences

**Positive:**
- Engine-enforced property types
- Dramatically improved static analysis
- Self-documenting data models

**Negative / Trade-offs:**
- Untyped `null` initial state requires `?Type` declarations
- Union types need PHP 8.0+
- Migrating legacy code is labour-intensive
