# ADR-048: Use nullsafe operator ?-> for null-propagation chains

- **Date:** 2020
- **PHP Version:** 8.0
- **Status:** Accepted

## Context

PHP code accessing nested nullable objects required defensive null checks at every step: `if ($user !== null && $user->getAddress() !== null) { $city = $user->getAddress()->getCity(); }`. PHP 8.0 introduced `?->` which short-circuits the chain and returns null if any link is null, without throwing a null pointer error.

## Decision

Use `$user?->getAddress()?->getCity()` wherever a nullable method/property chain is accessed. Combine with `??` for final fallback: `$user?->getAddress()?->getCity() ?? 'Unknown'`. Do not use `?->` as a substitute for designing non-nullable relationships — reserve it for genuinely optional associations.

## Consequences

**Positive:**
- Eliminates deeply nested null-check boilerplate
- Chain reads cleanly as a pipeline

**Negative / Trade-offs:**
- Overuse can mask design issues where null should be prevented by construction
- Null silently propagates through the chain hiding the source of the null
