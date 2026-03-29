# ADR-036: Add visibility modifiers to all class constants

- **Date:** 2016
- **PHP Version:** 7.1
- **Status:** Accepted

## Context

Before PHP 7.1, all class constants were implicitly public and could be accessed from anywhere. PHP 7.1 added `private`, `protected`, and `public` visibility to class constants, consistent with properties and methods. Using internal constants as public API without intention created coupling to implementation details.

## Decision

Declare all class constants with explicit visibility. Constants used only internally should be `private`. Constants that subclasses may use should be `protected`. Only constants that form part of the public API should be `public`. Apply visibility as part of the default coding standard.

## Consequences

**Positive:**
- Encapsulation of implementation details
- Enables refactoring of internal constants without breaking consumers

**Negative / Trade-offs:**
- Retroactive visibility requires audit of all consumers
- Static analysis or grep needed to determine if a constant is actually used externally
