# ADR-003: Use PHP sessions for stateful web interactions

- **Date:** 2002
- **PHP Version:** 4.3
- **Status:** Accepted

## Context

HTTP is stateless. PHP 4 introduced `session_start()` and `$_SESSION` as a built-in mechanism to persist user state across requests via a server-side file and a session cookie. The alternative was manually encoding state in cookies or hidden form fields.

## Decision

Use `session_start()` at the top of every page that requires user context. Store authenticated user identity and ephemeral UI state in `$_SESSION`. Never store sensitive data in client-side cookies.

## Consequences

**Positive:**
- Simple cross-request state, no custom token infrastructure needed.

**Negative / Trade-offs:**
- File-based sessions don't scale horizontally without a shared session store; session fixation attacks if not regenerating IDs.
