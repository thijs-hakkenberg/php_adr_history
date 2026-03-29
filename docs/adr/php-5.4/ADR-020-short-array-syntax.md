# ADR-020: Adopt short array syntax [] as standard

- **Date:** 2012
- **PHP Version:** 5.4
- **Status:** Accepted

## Context

PHP 5.4 introduced `[]` as an alias for `array()`. The verbose `array()` syntax dated to PHP 3 and was the only option for over a decade. Other modern languages (JavaScript, Python, Ruby) all use bracket notation, making PHP's `array()` stand out as unnecessarily verbose, especially in configuration and test fixture code.

## Decision

Use `[]` syntax for all new array literals. Migrate existing `array()` calls during normal code churn. The only exception is PHP < 5.4 compatibility requirements, which are effectively nonexistent for new projects.

## Consequences

**Positive:**
- Reduced boilerplate.
- Consistent with JS/JSON syntax familiar to frontend developers.

**Negative / Trade-offs:**
- Mixed codebases with both styles require a linting rule to enforce.
- No functional difference — purely stylistic.
