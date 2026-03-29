# ADR-055: Use fibers for cooperative concurrency and async integration

- **Date:** 2021
- **PHP Version:** 8.1
- **Status:** Accepted

## Context

PHP 8.1 introduced `Fiber` as a low-level primitive for cooperative multitasking. A Fiber can be suspended (`Fiber::suspend()`) and resumed with a value. This enables async event loops (like ReactPHP or Amp) to integrate PHP's execution model with non-blocking I/O without the overhead of threads. Prior to Fibers, async libraries used generator-based coroutines which were limited in how deeply they could compose.

## Decision

Use Fibers as the building block for async framework integration, not directly in application code. Application code should use higher-level async abstractions (promises, coroutines, async/await patterns) provided by Fiber-based frameworks. If building a concurrency primitive (event loop, task scheduler), implement it on top of Fibers.

## Consequences

**Positive:**
- Native cooperative concurrency, lower overhead than generators for async
- Enables `async/await`-style frameworks

**Negative / Trade-offs:**
- Low-level API not meant for direct application use; PHP's synchronous extensions still block
- Requires a Fiber-aware event loop to be useful
