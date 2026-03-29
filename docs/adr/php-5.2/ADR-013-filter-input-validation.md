# ADR-013: Use filter_var / filter_input for all external input validation

- **Date:** 2006
- **PHP Version:** 5.2
- **Status:** Accepted

## Context

PHP 5.2 introduced the filter extension with `filter_var()` and `filter_input()`. Before this, input validation relied on ad-hoc regex, `is_numeric()`, `preg_match()`, and manual sanitisation — inconsistently applied. `filter_input` accesses `$_GET`/`$_POST`/`$_SERVER` with validation in one call, preventing the raw superglobal from ever touching application logic.

## Decision

Validate and sanitise all input at the boundary using `filter_input(INPUT_GET, 'id', FILTER_VALIDATE_INT)` or `filter_var($value, FILTER_VALIDATE_EMAIL)`. Return `false` (invalid) or `null` (not present) and handle both cases explicitly. Never pass raw `$_GET`/`$_POST` values into SQL, HTML, or file paths.

## Consequences

**Positive:**
- Centralised, consistent validation reduces XSS and injection surface area
- Built-in filters cover the most common validation cases without custom regex

**Negative / Trade-offs:**
- The filter flags API is verbose and its documentation is often misread
- Complex validation logic beyond built-in filters still requires custom validators
- `FILTER_SANITIZE_*` functions can silently transform data rather than reject it, masking invalid input
