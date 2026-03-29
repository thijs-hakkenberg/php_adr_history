# ADR-001: Adopt procedural architecture with function-per-concern design

- **Date:** 2002
- **PHP Version:** 4.3
- **Status:** Accepted

## Context

PHP 4.3 lacked a mature OOP model. The `zend_execute` engine executed scripts top-to-bottom. Teams had to choose between monolithic scripts and function-based decomposition. There was no class autoloading, interfaces, or access modifiers.

## Decision

Organise application logic into named functions grouped by concern (one file per concern: `user.php`, `product.php`, `db.php`). Use `include`/`require` to compose pages. Avoid global state; pass data explicitly as function arguments.

## Consequences

**Positive:**
- Simple mental model, no framework dependency, easy to host anywhere.

**Negative / Trade-offs:**
- No encapsulation, name collisions as codebase grows, difficult to unit test.
