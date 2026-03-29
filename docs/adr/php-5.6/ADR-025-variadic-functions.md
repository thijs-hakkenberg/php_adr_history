# ADR-025: Use variadic ...args syntax instead of func_get_args()

- **Date:** 2014
- **PHP Version:** 5.6
- **Status:** Accepted

## Context

PHP 5.6 introduced `...$args` as a formal variadic parameter syntax. Before this, functions that accepted variable argument counts had to use `func_get_args()` inside the body — no type hint, no visible signature, nothing in the IDE or static analyser. The `...$args` syntax makes variable arguments a first-class part of the function signature.

## Decision

Replace all `func_get_args()` patterns with typed `...$args` variadic parameters. Add type hints where applicable (`string ...$names`). This makes the API self-documenting and enables static analysis.

## Consequences

**Positive:**
- Self-documenting signatures with IDE completion.
- Type-hintable, no runtime call to `func_get_args()`.

**Negative / Trade-offs:**
- The variadic parameter must be the last parameter.
- Only one variadic parameter allowed per function.
