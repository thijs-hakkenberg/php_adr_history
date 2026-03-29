# ADR-002: Use output buffering for response control

- **Date:** 2002
- **PHP Version:** 4.3
- **Status:** Accepted

## Context

PHP's default execution model sends output to the browser immediately as it is produced. This makes it impossible to set headers (e.g., `Location`, `Set-Cookie`) after any output has been echoed. Early PHP applications hit "headers already sent" errors frequently when mixing HTML and logic.

## Decision

Wrap application entry points in `ob_start()` / `ob_end_flush()` to buffer all output until the full response is ready. This allows headers to be set at any point before the buffer is flushed.

## Consequences

**Positive:**
- Eliminates headers-already-sent errors, enables response post-processing (compression, caching).

**Negative / Trade-offs:**
- Memory overhead for large responses, output errors are deferred and harder to trace.
