# ADR-032: Use anonymous classes for single-use implementations and test doubles

- **Date:** 2015
- **PHP Version:** 7.0
- **Status:** Accepted

## Context

PHP 7.0 introduced anonymous class syntax (`new class extends Foo {}`). Before this, creating a one-off implementation of an interface for a test or callback required defining a named class elsewhere, polluting the namespace. Anonymous classes allow inline definitions at the point of use.

## Decision

Use anonymous classes for: test doubles that implement an interface with minimal behaviour, event listeners used in one place, adapter implementations that wrap a single external call, and any implementation whose scope is a single function or test method.

## Consequences

**Positive:**
- Eliminates named-class pollution for one-off implementations
- Test doubles are collocated with tests

**Negative / Trade-offs:**
- Anonymous classes cannot be serialised by name
- Not reusable across tests
- Debugging stack traces show `anonymous@file:line` which is less readable than a named class
