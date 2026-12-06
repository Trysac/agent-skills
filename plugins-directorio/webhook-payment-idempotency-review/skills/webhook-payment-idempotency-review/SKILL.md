---
name: webhook-payment-idempotency-review
description: "Review payment webhook receivers and payment calls in Kotlin for signature checks, retries, duplicate events and reconciliation. Provider-neutral. Use when reviewing payment webhooks or preventing duplicate charges."
---

# Webhook and payment idempotency review

Review payment webhook receivers and payment calls in Kotlin and Java for signature checks, retries, duplicate events and reconciliation. Provider-neutral. Claude reads the sources; use on your own code only.

## When to use

- "Review my payment webhook" or "prevent duplicate charges."
- A controller receives an `event` and updates an order.
- Charge requests are sent without an `Idempotency-Key`.
- A signature is compared with `==`.

## When NOT to use

- Generic message consumers and outbox delivery: use outbox-idempotency.
- Payment provider account settings.
- PCI DSS scope assessment.
- Receivers in other languages.
- Smart contract payments: use solidity-contract-review.

## Procedure

1. Locate webhook receivers and payment calls in `*.kt` and `*.java` (skip `build/` and `.git/`). Skip comment lines.
2. Apply SK088-R01, R04 and R05 from [references/rules.md](references/rules.md).
3. Verify the signature is computed on the raw body and a time tolerance exists.
4. Verify deduplication by event id.
5. Verify idempotency keys on charge and refund calls.
6. Review reconciliation and out-of-order events with the checklist.
7. Report one line per finding, `file:line: RULE message`, with a fix. Results are heuristics: confirm each by reading the code.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
