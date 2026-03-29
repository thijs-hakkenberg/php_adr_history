# ADR-008: Use interface contracts to decouple concrete implementations

- **Date:** 2004
- **PHP Version:** 5.0
- **Status:** Accepted

## Context

PHP 5.0 introduced `interface` as a first-class language construct. Before this, decoupling was achieved through documentation conventions or duck typing, with no engine enforcement. Interfaces allow code to depend on behaviour contracts rather than concrete classes, enabling dependency inversion.

## Decision

Define interfaces for all service boundaries (e.g., `LoggerInterface`, `CacheInterface`, `RepositoryInterface`). Program to interfaces in constructors and type hints. Concrete implementations are details; swap them without changing consumers.

## Consequences

**Positive:**
- Testable (implementations replaceable with test doubles), flexible (multiple implementations), documents intent.

**Negative / Trade-offs:**
- Overhead in small codebases; interface proliferation without discipline; PHP has no default method support (until 8.x via traits).
