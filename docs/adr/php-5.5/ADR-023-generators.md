# ADR-023: Use generators for memory-efficient data streaming and iteration

- **Date:** 2013
- **PHP Version:** 5.5
- **Status:** Accepted

## Context

PHP 5.5 introduced generators via the `yield` keyword. Before generators, iterating over large datasets (database result sets, large files, computed sequences) required building the entire collection in memory before returning it. Generators allow a function to yield values one at a time, keeping memory usage constant regardless of sequence length.

## Decision

Use generators (`yield`) for: reading large files line by line, paginated database result iteration, infinite sequences, and pipeline-style data transformation. Replace `return []` with `yield` in functions where the caller iterates rather than operates on the full collection.

## Consequences

**Positive:**
- O(1) memory for large sequences.
- Enables lazy evaluation and infinite sequences.

**Negative / Trade-offs:**
- Generators cannot be rewound (single-pass).
- `yield` inside closures requires careful scoping.
- Less familiar idiom for teams new to it.
