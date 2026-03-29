# ADR-010: Use PDO as the database abstraction layer

- **Date:** 2005
- **PHP Version:** 5.1
- **Status:** Accepted

## Context

PHP 5.1 introduced PDO (PHP Data Objects) as a unified database access layer supporting MySQL, PostgreSQL, SQLite, and others through a single API. Prior to PDO, code was tied to driver-specific functions (`mysql_query`, `pg_query`), making database migration nearly impossible without rewriting all data-access code.

## Decision

Use PDO as the sole mechanism for database interaction. Configure it with `PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION` so errors throw exceptions. Abstract PDO behind a repository interface so the rest of the application never sees database details.

## Consequences

**Positive:**
- Database portability across MySQL, PostgreSQL, SQLite, and other supported drivers
- Uniform error handling via exceptions rather than per-driver return codes
- Built-in prepared statement support reduces injection risk

**Negative / Trade-offs:**
- Slight performance overhead compared to native driver extensions
- `mysql_` extension was still prevalent in legacy code, requiring parallel support during migration periods
