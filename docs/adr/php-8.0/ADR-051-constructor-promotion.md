# ADR-051: Use constructor property promotion for value objects and DTOs

- **Date:** 2020
- **PHP Version:** 8.0
- **Status:** Accepted

## Context

PHP value objects and DTOs had significant boilerplate: declare the property, declare the constructor parameter, assign in the constructor body. For a 5-property DTO this was 15 lines of repeated code. PHP 8.0 introduced constructor property promotion: adding a visibility modifier to a constructor parameter declares the property, receives the value, and assigns it in one step.

## Decision

Use constructor promotion for all classes that simply accept and store parameters (value objects, DTOs, commands, events). Use it only in constructors — not for complex setup that requires validation or transformation in the constructor body.

## Consequences

**Positive:**
- Eliminates boilerplate
- Co-locates property declaration with injection

**Negative / Trade-offs:**
- Mixing promoted and non-promoted parameters can be confusing
- Promoted properties cannot have default array values expressed inline in older syntax
