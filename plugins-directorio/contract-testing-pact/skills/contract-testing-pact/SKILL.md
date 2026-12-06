---
name: contract-testing-pact
description: "Write and review consumer-provider contract tests (Pact style) for Kotlin and Java services: interactions, matchers, provider states and verification. Use when writing consumer contracts or verifying a provider against them."
---

# Contract testing with Pact

Write and review consumer-provider contract tests (Pact style) for Kotlin and Java services. Claude reads sources and `*.pact.json` files; it runs no verification and never publishes to a broker. Use on your own code only.

## When to use

- "Write a consumer contract" or "verify the provider."
- The project uses `au.com.dius.pact` or has `*.pact.json` files.
- Hand-written HTTP mocks duplicate a contract.
- "Our services broke each other after a deployment."

## When NOT to use

- Classifying breaking changes and versioning policy: use api-breaking-change-policy.
- Running a Pact broker or the verification: run it in your build.
- Services outside Kotlin and Java.
- End-to-end or UI tests.
- Deciding which services to test first: use risk-based-test-strategy.

## Procedure

1. Identify the consumer, the provider and the interactions the consumer really uses.
2. Check the contracts and tests against [references/rules.md](references/rules.md): R01 (literal date or id) and R05 (no provider verification) are line-checkable; the rest by review.
3. Loosen matchers so the contract does not over-specify.
4. Define provider states for every interaction.
5. Review the provider-side verification test.
6. Deliver a report and a plan to publish the contract locally. Never publish to a broker.

Findings print as `file:line: RULE message`.

## Limits

Heuristic; does not execute anything.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
