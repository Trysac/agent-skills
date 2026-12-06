---
name: outbox-idempotency
description: "Review messaging code and config for the transactional outbox, idempotent consumers, retries, DLQ and offset commits (Kafka and similar) in Kotlin and Java sources. Use when reviewing event publishing or consumer reliability."
---

# Outbox and idempotency review

Review messaging code and configuration for the transactional outbox, idempotent consumers, retries, DLQ and offset commits (Kafka and similar) in Kotlin and Java sources and properties or YAML files. Claude reads files only.

## When to use

- "Review this Kafka or RabbitMQ producer or consumer for duplicate or lost messages."
- "Inspect @KafkaListener, KafkaProducer or enable.auto.commit settings."
- "A method writes to the database and calls send in the same function."

## When NOT to use

- Payment and webhook handlers: use webhook-payment-idempotency-review.
- Timeouts and retries on synchronous calls: use resilience-review.
- Consumer code outside Kotlin and Java.
- Broker sizing, partitions and cluster operations.
- Schema changes for the outbox table: use zero-downtime-migrations.

## Procedure

1. Identify producer classes, consumer listeners and config files (`.kt`, `.java`, `.properties`, `.yml`, `.yaml`).
2. Apply the three file-level rules in [references/rules.md](references/rules.md) to each file (SK043-R01, R03, R05).
3. For every database write paired with a broker send, verify whether a transactional outbox table is used.
4. Check consumer auto-commit (R03) and producer idempotence (R05).
5. Walk the rest of the checklist: idempotent consumers (dedupe key), retries with backoff, a DLQ, offsets committed after processing.
6. Propose minimal code and config fixes plus the outbox table schema in `references/rules.md`.
7. Report `file:line: RULE message`.

## Limits

File-level pattern matching; a write and a send in different classes are not paired.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
