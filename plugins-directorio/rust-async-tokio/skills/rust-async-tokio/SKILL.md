---
name: rust-async-tokio
description: "Review async Rust with tokio: blocking calls in the runtime, cancellation safety in select!, locks across await, unbounded channels, backpressure and shutdown. Use when reviewing async fn code and tokio tasks."
---

# Async Rust with tokio review

Review async Rust code that uses tokio: blocking calls inside async code, std mutex guards held across `.await`, unbounded channels, cancellation safety in `select!`, backpressure and shutdown. Claude reads the `.rs` files and reasons about them; the review is static.

## When to use

- Runtime stalls, high tail latency or deadlocks under load.
- Reviewing `async fn`, `tokio::spawn`, `tokio::select!` or `mpsc::unbounded_channel`.
- Suspected `std::thread::sleep`, blocking `std::fs` calls or a `std::sync::MutexGuard` held across `.await`.

## When NOT to use

- Synchronous Rust or runtimes other than tokio: the rules target tokio.
- Error types and unwrap use: use error-handling-review.
- Concurrency in Go, JVM or C#: use concurrency-review.
- Checking that crate APIs exist with the signatures used: use api-hallucination-check.
- Runtime profiling of a stalled service: use tokio-console or a profiler.

## Procedure

1. Locate `.rs` files containing `async fn`, `async {`, `tokio::spawn`, `select!` and channel definitions.
2. Track which lines are inside an async function or async block (use brace depth, ignore `//` comments) and which are inside a `spawn_blocking` closure, where blocking calls are allowed.
3. Apply the rules in [references/rules.md](references/rules.md): SK042-R01 blocking calls, SK042-R02 std mutex guard across `.await`, SK042-R04 unbounded channels. Also check cancellation safety, backpressure and shutdown by hand.
4. Propose concrete fixes: `tokio::time::sleep`, `spawn_blocking`, scoping or dropping the guard before `.await`, a bounded `mpsc::channel`.
5. Report each finding as `file:line: RULE message`. If braces do not balance, say the file could not be analysed reliably.

## Limits

Heuristics over text: macros and code generated elsewhere are not seen. Apply fixes and run `cargo check` only if the user permits.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
