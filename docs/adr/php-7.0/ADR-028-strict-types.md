# ADR-028: Enable declare(strict_types=1) in all files

- **Date:** 2015
- **PHP Version:** 7.0
- **Status:** Accepted

## Context

PHP 7.0 introduced scalar type declarations (`int`, `float`, `string`, `bool`) for function parameters and return values. By default, PHP coerces types silently (`"3"` accepted where `int` is expected). Adding `declare(strict_types=1)` at the top of a file turns coercion into a `TypeError`, making bugs visible rather than silent.

## Decision

Add `declare(strict_types=1)` as the first statement in every PHP file. Enforce this via CS fixer. With strict mode, functions receive exactly what they declare and callers are forced to pass correct types, turning type mismatches into catchable errors.

## Consequences

**Positive:**
- Type errors surface at development time rather than causing data corruption
- Makes static analysis more precise

**Negative / Trade-offs:**
- Strict mode is per-file (third-party code operates in coercive mode regardless)
- Requires discipline to enable everywhere
- Initial migration may reveal latent type bugs
