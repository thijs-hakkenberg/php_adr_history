# ADR-011: Use prepared statements for all parameterised SQL

- **Date:** 2005
- **PHP Version:** 5.1
- **Status:** Accepted

## Context

SQL injection was (and remains) the most common web vulnerability. PHP applications using string concatenation to build queries (`"SELECT * FROM users WHERE id = " . $_GET['id']`) were trivially exploitable. PDO's `prepare()`/`execute()` with bound parameters separates SQL structure from user-supplied data.

## Decision

Never concatenate user input into SQL strings. Use `$pdo->prepare()` with named (`:param`) or positional (`?`) placeholders and bind values via `execute([...])` or `bindParam`. For dynamic `IN` clauses, generate placeholder lists programmatically.

## Consequences

**Positive:**
- Eliminates SQL injection by structurally separating query logic from data
- Improves query plan caching on the database side for repeated queries

**Negative / Trade-offs:**
- More verbose than inline SQL for simple one-off queries
- Dynamic queries involving variable table or column names still require careful whitelisting, as placeholders cannot substitute identifiers
