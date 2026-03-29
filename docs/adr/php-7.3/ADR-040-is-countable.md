# ADR-040: Use is_countable() guard before count() calls

- **Date:** 2018
- **PHP Version:** 7.3
- **Status:** Accepted

## Context

PHP 7.3 introduced `is_countable()` to check whether a value implements `Countable` or is an array before calling `count()` on it. In PHP 7.2, passing a non-countable scalar to `count()` began emitting a deprecation warning. PHP 8.0 turned this into a TypeError. Code that assumed count worked on any value needed a guard.

## Decision

Wrap `count()` calls on values of uncertain type with `is_countable()` guards. Use `is_countable($val) ? count($val) : 0` as the canonical pattern. In greenfield code, type-hint parameters to `array|Countable` to eliminate the need for runtime checks.

## Consequences

**Positive:**
- Forward-compatible with PHP 8 strict count behaviour
- No spurious deprecation warnings

**Negative / Trade-offs:**
- Additional verbosity for what was previously a simple call
- Better solved by precise type hints at call sites
