# ADR-047: Replace switch with match expression for exhaustive value dispatch

- **Date:** 2020
- **PHP Version:** 8.0
- **Status:** Accepted

## Context

PHP 8.0 introduced `match`, a stricter alternative to `switch`. `switch` uses loose comparison (`==`), falls through by default, and does not require exhaustive coverage. `match` uses strict comparison (`===`), returns a value, throws `UnhandledMatchError` for unmatched values, and requires no `break`. These properties make `match` correct by construction where `switch` silently falls through.

## Decision

Replace `switch` statements with `match` expressions when: comparing a value against discrete cases, each case returns a value (rather than executing complex statement blocks), and exhaustiveness is required. Use `match(true)` as a cleaner alternative to long `if/elseif` chains.

## Consequences

**Positive:**
- No accidental fall-through
- Strict comparison
- Returns a value (usable in expressions)
- `UnhandledMatchError` for missed cases

**Negative / Trade-offs:**
- Each arm must be a single expression (no multi-statement arms without a closure)
- `default` arm still required if not all values are covered
