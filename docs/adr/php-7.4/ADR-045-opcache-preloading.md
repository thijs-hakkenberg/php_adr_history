# ADR-045: Enable OPcache preloading for production performance

- **Date:** 2019
- **PHP Version:** 7.4
- **Status:** Accepted

## Context

PHP 7.4 introduced OPcache preloading: a `preload_script` directive that runs a PHP file at server startup, loading classes and functions directly into the OPcache. At runtime, preloaded classes are available without any file read or compilation. This is especially impactful for frameworks and applications with hundreds of class files loaded on every request.

## Decision

Create a `preload.php` script that `require`s all frequently-used classes (framework core, domain entities, service layer). Configure `opcache.preload` and `opcache.preload_user` in `php.ini`. Profile before and after to confirm gains. Rebuild preload list when the class set changes significantly.

## Consequences

**Positive:**
- Measurable throughput improvement (10-30% reported for typical frameworks)
- Reduces per-request file I/O

**Negative / Trade-offs:**
- Preloaded code cannot be changed without restarting PHP-FPM
- Adds deployment complexity
- Preloading the wrong set of files can hurt via memory overhead
