# ADR-038: Use libsodium (sodium_*) for all cryptographic operations

- **Date:** 2017
- **PHP Version:** 7.2
- **Status:** Accepted

## Context

PHP 7.2 bundled libsodium as a core extension (`sodium_*` functions). Previously, PHP cryptography was fragmented: `mcrypt` (deprecated and unmaintained), `openssl` (complex and misuse-prone), and third-party libraries (require Composer). Libsodium provides modern, misuse-resistant primitives: `sodium_crypto_secretbox` for symmetric encryption, `sodium_crypto_sign` for signatures, `sodium_crypto_pwhash` for password hashing.

## Decision

Use sodium for all new cryptographic operations. `sodium_crypto_secretbox`/`unsecretbox` for symmetric encryption, `sodium_crypto_sign_*` for signing, `sodium_crypto_pwhash_str` for password hashing where `password_hash()` is insufficient. Retire `mcrypt` usage. Wrap operations in domain-specific services (e.g., `Encryptor`, `TokenSigner`) rather than calling sodium directly everywhere.

## Consequences

**Positive:**
- Modern, well-audited primitives by default, no extension installation needed (bundled)
- Hard to misuse API

**Negative / Trade-offs:**
- Key management complexity remains an application concern
- Sodium is lower-level than some use cases require (frameworks provide higher-level wrappers)
