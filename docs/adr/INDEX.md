# PHP Architecture Decision Records — Index

A historical reference of architectural choices introduced or enabled by each PHP version, from 4.3 through 8.4.

| ADR | PHP Version | Title | Status |
|-----|-------------|-------|--------|
| [ADR-001](php-4.3/ADR-001-procedural-architecture.md) | 4.3 | Adopt procedural architecture with function-per-concern design | Accepted |
| [ADR-002](php-4.3/ADR-002-output-buffering.md) | 4.3 | Use output buffering for response control | Accepted |
| [ADR-003](php-4.3/ADR-003-session-management.md) | 4.3 | Use PHP sessions for stateful web interactions | Accepted |
| [ADR-004](php-4.4/ADR-004-reference-handling.md) | 4.4 | Avoid returning references to temporary variables | Accepted |
| [ADR-005](php-5.0/ADR-005-oop-object-model.md) | 5.0 | Adopt OOP-first design with the PHP 5 object model | Accepted |
| [ADR-006](php-5.0/ADR-006-exception-based-error-handling.md) | 5.0 | Use exception-based error handling over return codes | Accepted |
| [ADR-007](php-5.0/ADR-007-visibility-enforcement.md) | 5.0 | Enforce visibility (public/protected/private) on all class members | Accepted |
| [ADR-008](php-5.0/ADR-008-interface-contracts.md) | 5.0 | Use interface contracts to decouple concrete implementations | Accepted |
| [ADR-009](php-5.0/ADR-009-spl-data-structures.md) | 5.0 | Adopt SPL data structures for complex collection needs | Accepted |
| [ADR-010](php-5.1/ADR-010-pdo-database-abstraction.md) | 5.1 | Use PDO as the database abstraction layer | Accepted |
| [ADR-011](php-5.1/ADR-011-prepared-statements.md) | 5.1 | Use prepared statements for all parameterised SQL | Accepted |
| [ADR-012](php-5.2/ADR-012-json-data-interchange.md) | 5.2 | Use JSON over PHP serialize/XML for data interchange | Accepted |
| [ADR-013](php-5.2/ADR-013-filter-input-validation.md) | 5.2 | Use filter_var / filter_input for all external input validation | Accepted |
| [ADR-014](php-5.3/ADR-014-namespace-organisation.md) | 5.3 | Adopt PSR-0 namespace-based code organisation | Accepted |
| [ADR-015](php-5.3/ADR-015-composer-dependency-management.md) | 5.3 | Use Composer for dependency management and autoloading | Accepted |
| [ADR-016](php-5.3/ADR-016-closures-over-create-function.md) | 5.3 | Use closures and callables instead of create_function | Accepted |
| [ADR-017](php-5.3/ADR-017-late-static-binding.md) | 5.3 | Use late static binding (static::) for inheritable factory methods | Accepted |
| [ADR-018](php-5.3/ADR-018-dir-constant.md) | 5.3 | Use \_\_DIR\_\_ for reliable file path resolution | Accepted |
| [ADR-019](php-5.4/ADR-019-traits.md) | 5.4 | Use traits for horizontal cross-cutting concerns | Accepted |
| [ADR-020](php-5.4/ADR-020-short-array-syntax.md) | 5.4 | Adopt short array syntax [] as standard | Accepted |
| [ADR-021](php-5.4/ADR-021-builtin-dev-server.md) | 5.4 | Use PHP's built-in development server for local development | Accepted |
| [ADR-022](php-5.5/ADR-022-password-hash.md) | 5.5 | Use password_hash / password_verify for password storage | Accepted |
| [ADR-023](php-5.5/ADR-023-generators.md) | 5.5 | Use generators for memory-efficient data streaming and iteration | Accepted |
| [ADR-024](php-5.5/ADR-024-finally-blocks.md) | 5.5 | Use finally blocks for guaranteed resource cleanup | Accepted |
| [ADR-025](php-5.6/ADR-025-variadic-functions.md) | 5.6 | Use variadic ...args syntax instead of func_get_args() | Accepted |
| [ADR-026](php-5.6/ADR-026-splat-operator.md) | 5.6 | Use splat operator for argument unpacking in function calls | Accepted |
| [ADR-027](php-5.6/ADR-027-constant-expressions.md) | 5.6 | Use constant expressions in const declarations | Accepted |
| [ADR-028](php-7.0/ADR-028-strict-types.md) | 7.0 | Enable declare(strict_types=1) in all files | Accepted |
| [ADR-029](php-7.0/ADR-029-return-type-declarations.md) | 7.0 | Add return type declarations to all functions and methods | Accepted |
| [ADR-030](php-7.0/ADR-030-null-coalescing-operator.md) | 7.0 | Use null coalescing operator ?? for null-fallback expressions | Accepted |
| [ADR-031](php-7.0/ADR-031-throwable-interface.md) | 7.0 | Catch Throwable to handle both Error and Exception uniformly | Accepted |
| [ADR-032](php-7.0/ADR-032-anonymous-classes.md) | 7.0 | Use anonymous classes for single-use implementations and test doubles | Accepted |
| [ADR-033](php-7.0/ADR-033-list-destructuring.md) | 7.0 | Use short list destructuring syntax for array unpacking | Accepted |
| [ADR-034](php-7.1/ADR-034-nullable-types.md) | 7.1 | Use nullable types ?Type instead of mixed-or-null patterns | Accepted |
| [ADR-035](php-7.1/ADR-035-void-return-type.md) | 7.1 | Declare void return type for side-effect-only methods | Accepted |
| [ADR-036](php-7.1/ADR-036-constant-visibility.md) | 7.1 | Add visibility modifiers to all class constants | Accepted |
| [ADR-037](php-7.1/ADR-037-iterable-type.md) | 7.1 | Use iterable type hint for array/Traversable parameters | Accepted |
| [ADR-038](php-7.2/ADR-038-libsodium-cryptography.md) | 7.2 | Use libsodium (sodium_*) for all cryptographic operations | Accepted |
| [ADR-039](php-7.2/ADR-039-object-type-hint.md) | 7.2 | Use object type hint for generic object parameters | Accepted |
| [ADR-040](php-7.3/ADR-040-is-countable.md) | 7.3 | Use is_countable() guard before count() calls | Accepted |
| [ADR-041](php-7.3/ADR-041-array-key-first-last.md) | 7.3 | Use array_key_first() and array_key_last() instead of reset()/end() | Accepted |
| [ADR-042](php-7.4/ADR-042-typed-properties.md) | 7.4 | Add type declarations to all class properties | Accepted |
| [ADR-043](php-7.4/ADR-043-arrow-functions.md) | 7.4 | Use arrow functions fn() for single-expression closures | Accepted |
| [ADR-044](php-7.4/ADR-044-null-coalescing-assignment.md) | 7.4 | Use null coalescing assignment ??= for lazy default initialisation | Accepted |
| [ADR-045](php-7.4/ADR-045-opcache-preloading.md) | 7.4 | Enable OPcache preloading for production performance | Accepted |
| [ADR-046](php-8.0/ADR-046-named-arguments.md) | 8.0 | Use named arguments for clarity on functions with many parameters | Accepted |
| [ADR-047](php-8.0/ADR-047-match-expression.md) | 8.0 | Replace switch with match expression for exhaustive value dispatch | Accepted |
| [ADR-048](php-8.0/ADR-048-nullsafe-operator.md) | 8.0 | Use nullsafe operator ?-> for null-propagation chains | Accepted |
| [ADR-049](php-8.0/ADR-049-union-types.md) | 8.0 | Use union types for flexible-but-bounded type contracts | Accepted |
| [ADR-050](php-8.0/ADR-050-attributes.md) | 8.0 | Use PHP 8 attributes instead of docblock annotations for metadata | Accepted |
| [ADR-051](php-8.0/ADR-051-constructor-promotion.md) | 8.0 | Use constructor property promotion for value objects and DTOs | Accepted |
| [ADR-052](php-8.0/ADR-052-jit-compiler.md) | 8.0 | Enable JIT compiler for CPU-intensive processing paths | Accepted |
| [ADR-053](php-8.1/ADR-053-native-enums.md) | 8.1 | Replace class constant patterns and fake enums with native enum | Accepted |
| [ADR-054](php-8.1/ADR-054-readonly-properties.md) | 8.1 | Use readonly properties to enforce value-object immutability | Accepted |
| [ADR-055](php-8.1/ADR-055-fibers.md) | 8.1 | Use fibers for cooperative concurrency and async integration | Accepted |
| [ADR-056](php-8.1/ADR-056-first-class-callables.md) | 8.1 | Use first-class callable syntax for method references | Accepted |
| [ADR-057](php-8.1/ADR-057-intersection-types.md) | 8.1 | Use intersection types for precise multi-interface constraints | Accepted |
| [ADR-058](php-8.1/ADR-058-never-type.md) | 8.1 | Use never return type for methods that always throw or exit | Accepted |
| [ADR-059](php-8.2/ADR-059-readonly-classes.md) | 8.2 | Use readonly class for fully immutable value objects | Accepted |
| [ADR-060](php-8.2/ADR-060-dnf-types.md) | 8.2 | Use DNF types for complex union-of-intersection type constraints | Accepted |
| [ADR-061](php-8.2/ADR-061-no-dynamic-properties.md) | 8.2 | Remove dynamic property usage and declare all class properties explicitly | Accepted |
| [ADR-062](php-8.3/ADR-062-typed-class-constants.md) | 8.3 | Add type declarations to class constants | Accepted |
| [ADR-063](php-8.3/ADR-063-json-validate.md) | 8.3 | Use json_validate() to separate JSON validation from parsing | Accepted |
| [ADR-064](php-8.4/ADR-064-property-hooks.md) | 8.4 | Use property hooks to replace getter/setter boilerplate | Accepted |
| [ADR-065](php-8.4/ADR-065-asymmetric-visibility.md) | 8.4 | Use asymmetric visibility for properties with controlled write access | Accepted |
| [ADR-066](php-8.4/ADR-066-array-find.md) | 8.4 | Use array_find() and array_find_key() over array_filter + reset idiom | Accepted |
