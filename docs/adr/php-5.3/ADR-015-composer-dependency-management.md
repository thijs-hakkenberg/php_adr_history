# ADR-015: Use Composer for dependency management and autoloading

- **Date:** 2009 (Composer released 2011, targeting PHP 5.3+)
- **PHP Version:** 5.3
- **Status:** Accepted

## Context

Before Composer, PHP libraries were distributed as PEAR packages or manual downloads. Projects checked vendor code into version control, vendor updates were manual, and autoloading was custom per-project. Composer (built on PHP 5.3 namespaces and closures) standardised dependency declaration, resolution, and autoloading across the entire ecosystem.

## Decision

Define all external dependencies in `composer.json` with explicit version constraints. Use `composer.lock` to pin transitive dependencies for reproducible builds. Never commit `vendor/` to version control. Use Composer's generated autoloader as the sole autoloading mechanism.

## Consequences

**Positive:**
- Reproducible builds across environments via `composer.lock`
- Automatic PSR-4 autoloading eliminates all manual `require` calls
- Access to the full Packagist ecosystem with dependency resolution

**Negative / Trade-offs:**
- `composer install` requires network access in CI environments without a local mirror
- Version constraint conflicts between packages require manual resolution
- `vendor/` directory can grow large, increasing disk usage and container image sizes
