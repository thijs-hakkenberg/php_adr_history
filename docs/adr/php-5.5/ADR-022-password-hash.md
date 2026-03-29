# ADR-022: Use password_hash / password_verify for password storage

- **Date:** 2013
- **PHP Version:** 5.5
- **Status:** Accepted

## Context

Prior to PHP 5.5, PHP applications typically used MD5 or SHA1 to hash passwords — both cryptographically broken for this purpose. Some used `crypt()` with bcrypt, but the API was difficult to use correctly (salt generation, cost tuning). PHP 5.5 introduced `password_hash()` and `password_verify()` as a safe-by-default bcrypt API that handles salt generation and supports algorithm upgrades.

## Decision

Use `password_hash($password, PASSWORD_DEFAULT)` when storing passwords. Use `password_verify($input, $hash)` to check. Use `password_needs_rehash()` on login to transparently upgrade hashes when `PASSWORD_DEFAULT` changes. Never implement custom hashing or store plaintext passwords.

## Consequences

**Positive:**
- Resistant to brute force with safe defaults (auto-generated salt, bcrypt).
- Future-proof via `PASSWORD_DEFAULT`.

**Negative / Trade-offs:**
- Bcrypt is intentionally slow — high-volume registration flows may need rate limiting.
- Very long passwords (>72 bytes) are silently truncated by bcrypt.
