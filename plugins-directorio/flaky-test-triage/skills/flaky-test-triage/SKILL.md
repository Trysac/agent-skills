---
name: flaky-test-triage
description: "Diagnose flaky Java tests by cause: timing, shared state, ordering, randomness, time and I/O. Reads test sources and returns causes with minimal fixes. Use when a Java test fails intermittently."
---

# Flaky test triage

Find why a Java test fails at random by reading its source. Claude never runs or repeats tests; it reads only the files you point it at, on your own code.

## When to use

- "This test fails sometimes" or "fix the flaky test."
- A test uses `Thread.sleep`, `new Date()` or an unseeded `Random`.
- Tests that share order or static state.
- Failures that happen only in CI.

## When NOT to use

- Running tests repeatedly to prove flakiness: use your CI rerun data.
- Tests in languages other than Java.
- Weak assertions rather than flakiness: use ai-test-reviewer.
- Production concurrency bugs: use concurrency-review.
- Slow pipelines in general: use gitlab-azure-pipelines-optimizer.

## Procedure

1. Receive the test name or list of tests; read the `*Test.java` sources.
2. Apply rules SK091-R01 to R03 line by line (text after `//` ignored):
   - R01: `Thread.sleep(` or `TimeUnit.X.sleep(` used to wait for another thread or async result.
   - R02: wall clock use: `LocalDateTime/LocalDate/LocalTime/Instant/ZonedDateTime/OffsetDateTime.now()`, `new Date()`, `System.currentTimeMillis`, `System.nanoTime`.
   - R03: `new Random()` without a seed or `Math.random()`.
3. Check R04 to R07 by reading the code, using [references/causes.md](references/causes.md).
4. Classify each probable cause; ask whether it fails only in CI (slower machine, parallel run, other time zone, other order).
5. Propose the minimal fix from `references/causes.md`.
6. If the fix cannot land now, quarantine with a reason and a date.
7. Deliver the report: cause, `file:line` and minimal fix per test.

## Limits

Line based; it does not know which tests are flaky; that comes from you.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
