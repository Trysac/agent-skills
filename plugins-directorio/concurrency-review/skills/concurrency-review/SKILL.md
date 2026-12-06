---
name: concurrency-review
description: "Review concurrency in Go, Java/JVM and C# async code: goroutine leaks, deadlocks, data races, async void, blocking calls and pinned virtual threads. Use when reviewing concurrent code or debugging hangs."
---

# Concurrency review

Systematic static review of concurrent code in Go, Java/Kotlin (JVM) and C#. Claude reads code and never executes it.

## When to use

- "Review concurrency, thread safety or async patterns in this Go, Java/Kotlin or C# code."
- "Diagnose this deadlock, hang or blocked service."
- "Look for goroutine leaks or data races."
- "Migrate to virtual threads" or "clean up async void and .Result calls."

## When NOT to use

- Proving the absence of races: run the Go race detector, thread sanitizers or load tests.
- Rust async on Tokio: use rust-async-tokio.
- Duplicate message delivery across services: use outbox-idempotency.
- Timeouts, retries and circuit breakers: use resilience-review.
- Other languages.

## Procedure

1. Detect languages by extension: `.go`, `.java`, `.kt`, `.cs`.
2. Walk each file against the checklist in [references/rules.md](references/rules.md). The rules with a line pattern (R02, R03, R11, R12) are the most mechanical; read the rest by judgement.
3. Classify every finding as confirmed, suspicious or false positive after reading the surrounding lines.
4. For Go, suggest `go test -race ./...` and a small test that reproduces the race or leak.
5. Propose the smallest safe fix: `context.Context` cancellation, `wg.Add(1)` before `go`, `defer mu.Unlock()`, `ReentrantLock` for virtual threads, `async Task` with `await`.
6. Report findings grouped by severity as `file:line: RULE message`, noting that the review is heuristic.

## Limits

Static and heuristic: it can miss races and over-report. Comments are ignored.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
