# ADR-053: Replace class constant patterns and fake enums with native enum

- **Date:** 2021
- **PHP Version:** 8.1
- **Status:** Accepted

## Context

PHP 8.1 introduced native enums (`enum Status { case Active; case Inactive; }`). Before this, PHP developers simulated enums with class constants, `SplEnum` (unmaintained), or third-party libraries. These fake enums offered no type safety — a function accepting `Status::ACTIVE` would silently accept any integer or string. PHP enums are backed by the type system.

## Decision

Replace all class-constant enum simulations with native `enum`. Use `enum` for all domain value objects that represent a fixed set of values. Use backed enums (`enum Status: string`) for values that map to database or API strings. Implement interfaces on enums for behaviour.

## Consequences

**Positive:**
- Type-safe (only valid enum cases accepted), exhaustive `match` with no default needed
- Implements interfaces, `cases()` for all values, serialisable as backed enums

**Negative / Trade-offs:**
- Cannot extend enums (no inheritance)
- Cannot add properties except via interfaces; backed enum cases must be unique
