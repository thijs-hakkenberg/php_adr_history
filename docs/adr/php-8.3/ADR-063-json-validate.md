# ADR-063: Use json_validate() to separate JSON validation from parsing

- **Date:** 2023
- **PHP Version:** 8.3
- **Status:** Accepted

## Context

PHP 8.3 added `json_validate()` as a standalone function that checks whether a string is valid JSON without parsing it into a PHP structure. Before this, the only way to validate JSON was to call `json_decode()` and check `json_last_error()` — which both validated and fully parsed the string, wasting memory and CPU when only validation was needed.

## Decision

Use `json_validate($string)` at input boundaries to reject invalid JSON before processing. When both validation and parsing are needed (the common case), `json_decode()` alone is still sufficient — checking `json_last_error() === JSON_ERROR_NONE`. Use `json_validate()` only when validation is the only goal (e.g., a health check, schema validation step, or pre-flight check before expensive processing).

## Consequences

**Positive:**
- Zero-allocation JSON validation
- Clean separation of validation from parsing concerns

**Negative / Trade-offs:**
- Only available PHP 8.3+
- Does not validate JSON schema (only syntax)
- The niche use case means it has limited impact on most applications
