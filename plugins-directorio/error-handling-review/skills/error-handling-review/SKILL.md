---
name: error-handling-review
description: "Review error handling in Go (errors.Is/As, wrapping), Rust (Result, thiserror, anyhow, unwrap) and Kotlin (Result, exceptions, coroutine cancellation) against a written checklist. Claude reads the source and reports findings by rule. Use when reviewing or writing error paths, or removing panics."
---

# Error Handling Review

Review Go, Rust and Kotlin source files to eliminate swallowed errors, broken error chains, unguarded panics and silent exception handlers. Claude reads the code and applies the rules below; no program is run.

## When to use

- The user asks to review error handling in Go, Rust or Kotlin.
- The user asks whether to use `errors.Is` / `errors.As` vs `==` or type assertions in Go.
- The user wants to remove `.unwrap()` / `.expect()` in Rust or choose between `thiserror` and `anyhow`.
- The user wants to audit `catch` blocks, `runCatching` or coroutine cancellation in Kotlin.

## Procedure

1. Detect the language (`.go`, `.rs`, `.kt`) and whether the target is a reusable library or an application binary. List files with Glob.
2. Read the files and apply the rules below. The first four are mechanical (a line pattern); the rest need judgment. Idiomatic fixes are in [references/checklists.md](references/checklists.md).
3. For each finding, decide whether it is a genuine defect or an intentional boundary decision (for example a deliberate `unwrap` on a static regex).
4. Propose the idiomatic fix and a test for the error path. Edit only when the user asks.
5. After a fix, re-read the changed code and re-apply the rules.
6. Emit a concise severity-grouped summary.

## Mechanical rules (match line by line, ignoring text after `//`)

| Rule | Language | Flag |
|---|---|---|
| SK018-R01 | Go | a line of the form `_ = call(...)`: the error return is discarded with the blank identifier |
| SK018-R03 | Go | `err == X` or `err != X` where X is anything other than `nil` (direct comparison instead of `errors.Is`) |
| SK018-R07 | Rust | `.unwrap()` or `.expect(` outside test code. Skip files under `tests/` or named `*_test.rs`, and everything after a `#[cfg(test)]` line in a file |
| SK018-R12 | Kotlin | a `catch (...) { }` with an empty body on the same line |

## Judgment rules

| Rule | Language | Flag |
|---|---|---|
| SK018-R02 | Go | `fmt.Errorf` that wraps an error with `%v` or `%s` instead of `%w` |
| SK018-R04 | Go | a type assertion on an error (`err.(*PathError)`) instead of `errors.As` |
| SK018-R08 | Rust | public library APIs returning `anyhow::Result` (use typed `thiserror` enums); `anyhow` is for application binaries |
| SK018-R12 | Kotlin | multi-line `catch` bodies that are empty or only log, with no fallback, wrap-and-rethrow or typed `Result` |
| SK018-R13 / R14 | Kotlin | `CancellationException` swallowed inside `try`/`catch` or `runCatching` in `suspend` functions |

## Report format

`file:line: RULE message`, grouped by severity (mechanical defects first). End with a short count and what was not covered.

## Limits

Line-based matching can miss multi-line constructs and can flag intentional decisions; check each finding in context. This review does not run tests or compile the code.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
