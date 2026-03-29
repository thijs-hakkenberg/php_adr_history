# ADR-021: Use PHP's built-in development server for local development

- **Date:** 2012
- **PHP Version:** 5.4
- **Status:** Accepted

## Context

PHP 5.4 introduced `php -S localhost:8000` as a single-command development web server. Previously, local PHP development required installing and configuring Apache with `mod_php` or Nginx with PHP-FPM — significant setup overhead. The built-in server handles routing and executes PHP files without any configuration.

## Decision

Use `php -S localhost:8000 -t public/` for local development. Add a `composer.json` script (`"serve": "php -S localhost:8000 -t public/"`) for team consistency. Use Apache/Nginx + PHP-FPM only in staging and production environments.

## Consequences

**Positive:**
- Zero-config local server.
- No Apache/Nginx dependency on developer machines.

**Negative / Trade-offs:**
- Single-threaded (one request at a time).
- No `.htaccess` support.
- Does not replicate production server behaviour exactly.
