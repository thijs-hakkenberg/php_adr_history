# ADR-018: Use __DIR__ for reliable file path resolution

- **Date:** 2009
- **PHP Version:** 5.3
- **Status:** Accepted

## Context

PHP 5.3 introduced the `__DIR__` magic constant as a shorthand for `dirname(__FILE__)`. Pre-5.3 code used `require_once dirname(__FILE__) . '/relative/path.php'` to get the directory of the current script. This pattern was verbose and error-prone when combined with `chdir()` or varied working directories.

## Decision

Use `__DIR__` for all file includes and path constructions that must be relative to the current file. Never use relative paths (e.g., `require 'lib/foo.php'`) as they resolve from the working directory, not the script location.

## Consequences

**Positive:**
- Paths resolve correctly regardless of the working directory from which the application is invoked
- More readable than the `dirname(__FILE__)` equivalent it replaces

**Negative / Trade-offs:**
- None significant; this is purely a readability and correctness improvement over the pre-5.3 pattern
