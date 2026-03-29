# ADR-062: Add type declarations to class constants

- **Date:** 2023
- **PHP Version:** 8.3
- **Status:** Accepted

## Context

PHP 8.3 introduced typed class constants (`public const string VERSION = '1.0'`). Before this, class constants were untyped — they could technically hold any value and there was no engine enforcement of the declared type in docblocks. A constant declared as `string` in a docblock could be reassigned to `int` in a subclass without error, breaking contracts silently.

## Decision

Add type declarations to all class constants in new code. Migrate existing constants during normal maintenance. Use the most specific type possible (`string`, `int`, `bool`, specific class names). This is particularly important for constants overridden in subclasses — the type declaration prevents incompatible overrides.

## Consequences

**Positive:**
- Engine-enforced constant types
- Prevents subclass type violations
- Self-documenting

**Negative / Trade-offs:**
- PHP 8.3+ only; legacy codebases need migration
- `const` type declarations cannot be widened in subclasses (which is the correct constraint but may surprise developers)
