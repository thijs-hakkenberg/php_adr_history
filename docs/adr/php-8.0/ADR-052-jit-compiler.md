# ADR-052: Enable JIT compiler for CPU-intensive processing paths

- **Date:** 2020
- **PHP Version:** 8.0
- **Status:** Accepted

## Context

PHP 8.0 shipped a JIT (Just-In-Time) compiler integrated into OPcache. The JIT compiles frequently-executed code to machine code at runtime, bypassing the interpreter. For typical web requests (I/O-bound, database-heavy), JIT provides minimal benefit. For CPU-intensive PHP (image processing, scientific computation, algorithmic work), gains can be substantial.

## Decision

Enable JIT in production for applications with CPU-intensive workloads: `opcache.jit=tracing` and `opcache.jit_buffer_size=128M`. For typical request/response web applications, measure before enabling — the overhead may not justify the complexity. Benchmark the specific application before committing to JIT-on.

## Consequences

**Positive:**
- Significant speedup for CPU-bound PHP code
- No code changes required

**Negative / Trade-offs:**
- Increases memory usage (JIT buffer)
- Adds startup time
- Debugging JIT-compiled code is harder
- Minimal benefit for I/O-bound web apps
