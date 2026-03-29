# ADR-064: Use property hooks to replace getter/setter boilerplate

- **Date:** 2024
- **PHP Version:** 8.4
- **Status:** Accepted

## Context

PHP 8.4 introduced property hooks — `get` and `set` blocks attached to property declarations. Before this, encapsulating property access with validation or transformation required private backing properties with explicit `getX()`/`setX()` methods. This doubled the number of declarations for any managed property and broke array/object access symmetry.

## Decision

Use property hooks for properties that require transformation on read (`get`) or validation on write (`set`): `public string $email { set(string $val) { $this->email = strtolower($val); } }`. Use backed properties (with `$this->propName` reference in the hook) for complex computed access. Retain explicit getters/setters when interface contracts require them.

## Consequences

**Positive:**
- Fewer lines of boilerplate
- Property access syntax instead of method calls
- Validation co-located with declaration

**Negative / Trade-offs:**
- PHP 8.4+ only
- Cannot use property hooks on static properties
- Hooks are invisible in `get_object_vars()` unless the property is virtual
- Interface adoption is gradual
