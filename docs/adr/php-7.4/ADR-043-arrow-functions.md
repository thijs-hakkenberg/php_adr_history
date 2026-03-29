# ADR-043: Use arrow functions fn() for single-expression closures

- **Date:** 2019
- **PHP Version:** 7.4
- **Status:** Accepted

## Context

PHP 7.4 introduced arrow functions (`fn($x) => $x * 2`) as a short-form closure syntax. Before this, single-expression closures using outer-scope variables required `use ($var)` captures, which was verbose for simple transformations. Arrow functions automatically capture variables from the enclosing scope by value.

## Decision

Use arrow functions for short single-expression callbacks (array_map, array_filter, usort, event handlers). Use traditional closures when: multiple statements are needed, the function body is longer than one expression, or you need to mutate outer variables via reference.

## Consequences

**Positive:**
- Reduced boilerplate
- Implicit scope capture
- Consistent with other languages' lambda syntax

**Negative / Trade-offs:**
- Single expression only
- Implicit capture by value (cannot mutate outer variables)
- May be less readable than a named function if the expression is complex
