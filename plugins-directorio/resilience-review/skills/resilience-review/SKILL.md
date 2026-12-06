---
name: resilience-review
description: "Audit remote-call resilience in .NET, Java and Go: timeouts, retries with backoff and jitter, circuit breakers, bulkheads, retry amplification and idempotency of retried calls. Use when reviewing how a service handles failing dependencies."
---

# Resilience review

Audit remote-call resilience in .NET, Java/Kotlin and Go: timeouts, retries with backoff and jitter, circuit breakers, bulkheads, retry amplification and idempotency of retried calls. Claude reads the code; the audit is static. Show the budget arithmetic.

## When to use

- "Review retries, timeouts, circuit breakers or bulkheads in this service."
- "These HttpClient, RestTemplate, WebClient or http.Client calls have no timeout."
- "Audit this Polly or Resilience4j config, or this manual retry loop."
- "Do nested retries amplify load?"

## When NOT to use

- Idempotency of message consumers and outbox delivery: use outbox-idempotency.
- In-process concurrency bugs: use concurrency-review.
- Error type design and wrapping: use error-handling-review.
- Chaos testing or load testing a live system.
- Other languages.

## Procedure

1. Inventory outbound calls: HTTP and RPC clients and resilience wrappers in `.cs`, `.java`, `.kt`, `.go` files (skip comment lines).
2. Apply the rules in [references/rules.md](references/rules.md): SK044-R01 missing timeouts and SK044-R02 retries without backoff and jitter have precise file-level patterns.
3. Compute the timeout budget and retry amplification with the formulas there.
4. Check that retried mutations (`POST`) carry an `Idempotency-Key` (R03).
5. Recommend language-specific policies from the table in `references/rules.md`.
6. Report `file:line: RULE message`.

## Limits

File-level heuristics: a timeout configured in another file is not seen.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
