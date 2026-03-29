# ADR-005: Adopt OOP-first design with the PHP 5 object model

- **Date:** 2004
- **PHP Version:** 5.0
- **Status:** Accepted

## Context

PHP 5.0 replaced the PHP 4 object model with Zend Engine 2, which introduced objects passed by handle (not copied by value), consistent `__construct`/`__destruct`, proper inheritance, and abstract/final classes. The PHP 4 model copied objects on assignment, causing subtle bugs and poor performance. PHP 5 finally made OOP viable for production architecture.

## Decision

Design new application code using classes and objects. Use `__construct` for dependency injection, `abstract` classes for shared behaviour templates, and `final` where inheritance should be prohibited. Treat PHP 4 procedural patterns as legacy to be migrated.

## Consequences

**Positive:**
- Encapsulation, testability, reuse via inheritance and composition.

**Negative / Trade-offs:**
- Higher learning curve, performance overhead for small scripts, risk of over-engineering.
