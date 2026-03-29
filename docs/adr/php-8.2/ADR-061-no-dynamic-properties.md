# ADR-061: Remove dynamic property usage and declare all class properties explicitly

- **Date:** 2022
- **PHP Version:** 8.2
- **Status:** Accepted

## Context

PHP 8.2 deprecated dynamic properties — setting properties on objects that are not declared in the class definition (`$obj->unknownProp = 'value'`). PHP 9.0 will throw an error for this. Dynamic properties were a common source of typo bugs (misspelling a property name silently created a new one) and made static analysis nearly impossible.

## Decision

Audit all classes for dynamic property usage. Declare all used properties explicitly with types and visibility. For classes that need arbitrary property bags by design (e.g., magic `__get`/`__set`), add `#[\AllowDynamicProperties]` attribute to suppress the deprecation while refactoring.

## Consequences

**Positive:**
- Eliminates accidental property creation from typos
- Enables static analysis, prepares for PHP 9

**Negative / Trade-offs:**
- Legacy codebases with widespread dynamic properties require significant audit work
- Some legitimate use cases (dynamic proxy objects) need `#[\AllowDynamicProperties]`
