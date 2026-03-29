# ADR-009: Adopt SPL data structures for complex collection needs

- **Date:** 2004
- **PHP Version:** 5.0
- **Status:** Accepted

## Context

PHP arrays are general-purpose and flexible but carry O(n) overhead for operations best served by typed structures. PHP 5.0 shipped the Standard PHP Library (SPL) with `SplStack`, `SplQueue`, `SplDoublyLinkedList`, `SplMinHeap`, `SplFixedArray`, and iterators. Using a raw array where a stack or queue is semantically needed obscures intent.

## Decision

Use SPL data structures when the algorithmic contract matters: `SplStack` for LIFO, `SplQueue` for FIFO, `SplMinHeap`/`SplMaxHeap` for priority queues, `SplFixedArray` for memory-efficient fixed-length arrays. Use `ArrayObject` for arraylike objects that need method behaviour.

## Consequences

**Positive:**
- Semantic clarity, engine-enforced access patterns, performance benefits for specific use cases.

**Negative / Trade-offs:**
- SPL API is verbose and inconsistent; team familiarity required; overkill for simple lists.
