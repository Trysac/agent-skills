---
name: api-hallucination-check
description: "Verify that APIs used in changed Go, Rust or Java code exist with the same signature in the project and its local dependency sources. Use when generated code calls library APIs that must be verified before trusting them."
---

# API hallucination check

Verify that functions, methods and imports introduced in Go, Rust or Java code exist in the project and its local dependency sources before trusting generated calls. Claude searches files on disk; it does not build, download or connect to a registry.

## When to use

- "Does this API or method actually exist?"
- "The compiler says a method, function or crate cannot be resolved."
- "I just generated Go, Rust or Java code that calls an unfamiliar library."

## When NOT to use

- Checking whether a package exists in a registry: use hallucinated-dependency-check.
- Languages other than Go, Rust and Java.
- Dependencies whose sources are not on disk (vendor directory, module cache, extracted jars): the check is offline.
- Behavioural correctness of a call that exists: write tests for that.
- Version upgrades where many signatures changed: use the stack's migration skill.

## Procedure

1. Identify the changed `.go`, `.rs` or `.java` files.
2. Ask for the local dependency source folders (for example `vendor/` or unpacked sources). Never invent them.
3. SK016-R06, undeclared dependency:
   - Go: each external `import "example.com/org/pkg"` matches a `require` in `go.mod`.
   - Rust: for each `use crate_name::...` (ignore `std`, `core`, `alloc`, `crate`, `self`, `super`) the crate appears under dependencies in the nearest `Cargo.toml` (same folder or parent).
   - Java: each external `import org.example.Type;` matches a `<dependency>` in `pom.xml`.
4. SK016-R01, missing symbol: for each qualified call `Name.method(` or `path::function(` in the changed code, search the dependency folders for a declaration (`func`, `fn`, `public`, `void`, `int`, `boolean`, `String` followed by the symbol name). If the namespace exists locally and the symbol is missing, report it and propose the closest public symbol.
5. SK016-R07, unresolved: if no dependency source folder was provided for a namespace, report the symbol as unresolved because sources are missing. Never call it hallucinated without checking its source.
6. Fix call sites or add the missing dependency to `go.mod`, `Cargo.toml` or `pom.xml`, then re-check.
7. State explicitly which symbols stayed SK016-R07.

## Output

`file:line: RULE message` per finding, then a list of fixes and the unresolved list.

## Limits

Name-based search; it does not compare full signatures semantically or resolve overloads.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
