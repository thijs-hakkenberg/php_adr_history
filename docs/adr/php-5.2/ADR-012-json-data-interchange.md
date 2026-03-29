# ADR-012: Use JSON over PHP serialize/XML for data interchange

- **Date:** 2006
- **PHP Version:** 5.2
- **Status:** Accepted

## Context

PHP 5.2 bundled `json_encode`/`json_decode` as core functions (previously a PECL extension). JSON is human-readable, language-agnostic, and far more compact than XML. PHP's `serialize()`/`unserialize()` produces PHP-specific binary strings and is a security risk if deserializing untrusted data (object injection attacks).

## Decision

Use JSON for all data interchange between services, for caching structured data, and for API responses. Never use `serialize()` for data that crosses a trust boundary. Use XML only when interoperating with systems that require it.

## Consequences

**Positive:**
- Interoperability with JavaScript frontends and external APIs without transformation
- Human-readable output simplifies debugging and logging

**Negative / Trade-offs:**
- JSON loses PHP type fidelity — no distinction between integers and floats, no native objects vs arrays distinction
- `json_decode` returns `stdClass` by default, requiring the explicit `true` parameter to receive associative arrays, which is a common source of bugs
