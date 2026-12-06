---
name: kotlin-server
description: "Write and review server-side Kotlin: structured concurrency, cancellation, Flow, dispatchers, Ktor and Spring coroutines. Use when editing suspend functions, scopes or Flow pipelines."
---

# Kotlin server review

Write and review server-side Kotlin (Ktor or Spring coroutines): structured concurrency, cancellation, Flow and dispatchers. Claude reads `.kt` files and proposes targeted patches; the user runs the tests.

## When to use

- "Review this Kotlin backend that uses suspend functions, CoroutineScope or Flow."
- "Convert this blocking service code to structured coroutines."
- Code with `GlobalScope`, `runBlocking`, `Thread.sleep` or broad `catch (e: Exception)`.

## When NOT to use

- Kotlin Android or Compose UI: use android-compose-review.
- Messaging reliability (outbox, idempotent consumers): use outbox-idempotency.
- Result and exception design across a codebase: use error-handling-review.
- Spring configuration, transactions and JPA: use spring-boot3-review.
- Java-only modernization: use java21-modernize.

## Procedure

1. Identify the framework (Ktor routing DSL or Spring coroutine controllers) and entry points.
2. Read each `.kt` file (comments after `//` ignored) and apply SK037-R01 to R07 from [references/rules.md](references/rules.md). A handler is a `suspend fun`, a Spring `@GetMapping`/`@PostMapping`/`@PutMapping`/`@DeleteMapping` method, or a Ktor `get/post/put/delete("...") {` block.
3. Classify findings: leak risk (R01, R06), thread starvation (R02, R04), cancellation breakage (R03), Flow safety (R05), testability (R07).
4. Propose targeted patches: an injected `CoroutineScope`, `withContext(ioDispatcher)`, rethrowing `CancellationException`.
5. If asked, apply them and re-read to confirm no findings remain.
6. Summarize as `file:line: RULE message`, with remaining manual follow-ups.

## Limits

Line-based heuristics; confirm each finding in context.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
