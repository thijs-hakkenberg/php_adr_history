# ADR-014: Adopt PSR-0 namespace-based code organisation

- **Date:** 2009
- **PHP Version:** 5.3
- **Status:** Accepted

## Context

PHP 5.3 introduced namespaces, ending the era of prefixed class names (`Zend_Db_Adapter_Pdo_Mysql`). The PHP-FIG group formalised PSR-0, which mapped namespace hierarchy to directory hierarchy. Without namespaces, large codebases suffered from class name collisions when integrating third-party libraries.

## Decision

Adopt PSR-0 (later PSR-4) namespace conventions. Map top-level vendor namespace to the `src/` directory (e.g., `Acme\Blog\Post` → `src/Blog/Post.php`). Register with Composer's autoloader. Never use global class names for new code.

## Consequences

**Positive:**
- No class name collisions when integrating multiple third-party libraries
- Logical directory structure mirrors namespace hierarchy, aiding navigation
- Composer autoloading works automatically without manual `require` statements

**Negative / Trade-offs:**
- Migration of legacy prefixed class names requires mass rename across the codebase
- Deeply nested namespaces become verbose in fully-qualified form
- `use` import statements add boilerplate at the top of every file
