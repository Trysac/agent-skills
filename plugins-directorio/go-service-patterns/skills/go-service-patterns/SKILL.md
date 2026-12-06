---
name: go-service-patterns
description: "Review and write production Go services: context propagation, errgroup, graceful shutdown, slog and HTTP timeouts. Use when editing Go servers, workers or main.go wiring."
---

# Go service patterns

Review and write production Go services: timeouts, goroutine ownership, graceful shutdown, context propagation and structured logging. Claude reads the code and proposes minimal patches; it runs `go test` only if you allow it.

## When to use

- "Review this Go backend service" or "add graceful shutdown."
- Creating or editing `main.go` with `http.Server` or background workers.
- `go func(`, `context.Background()` or `log.Printf` inside HTTP handlers.
- "Propagate cancellation, deadlines or HTTP timeouts."

## When NOT to use

- Writing or fixing Go tests: use go-test-craft.
- Go dependency risks: use go-deps-review.
- Deep concurrency bugs (leaks, races, deadlocks): use concurrency-review.
- Error wrapping in detail: use error-handling-review.
- Retries and circuit breakers on outbound calls: use resilience-review.

## Procedure

1. Locate entry points and wiring (`main.go`, HTTP handlers, worker loops). Read non-test `.go` files, skipping `vendor/` and hidden folders.
2. Apply the seven rules in [references/rules.md](references/rules.md).
3. Prioritize by severity: shutdown blockers (R01, R03, R04) first, then context and timeout propagation (R02, R05, R07), then logging (R06).
4. Propose a minimal patch per finding, citing the rule id.
5. If allowed, apply the patch and run `go test ./...`; re-read the code and confirm the finding is gone.
6. Summarize resolved items and remaining risks. Output `file:line: RULE message`.

## Limits

Heuristic reading; confirm each finding in context.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
