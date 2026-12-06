---
name: schema-index-design-review
description: "Review relational schemas (DDL files) and indexes against the queries you provide: missing keys and constraints, redundant or unusable indexes and type choices. Use when reviewing DDL or choosing indexes for a set of queries."
---

# Schema and index design review

Review relational schemas (DDL) and indexes against the queries you provide: missing keys and constraints, unindexed foreign keys, redundant indexes and type choices. Offline and file-based: Claude reads the SQL and never connects to a database.

## When to use

- "Review this schema", "design tables for...", "which indexes do I need?"
- A DDL is pasted together with queries, or a migration creates tables.

## When NOT to use

- Tuning one slow query with its plan: use postgres-explain-review or mysql-explain-tuning.
- Rolling out the schema change safely: use zero-downtime-migrations.
- EF Core migrations: use ef-core-migrations-review.
- Schemas without the query list: index advice needs the queries.
- Analytics models in dbt: use dbt-sql-model-review.

## Procedure

1. Locate the DDL and the query files (`.sql`).
2. Parse the DDL (ignore `--` comments, split statements on `;`) and apply SK073-R01 to R03 from [references/rules.md](references/rules.md).
3. Walk through the modeling checklist there against the queries by hand.
4. Propose corrected DDL without applying it.
5. For each proposed index, cite the query that uses it.
6. Warn that every new index costs writes and storage.
7. Emit a Markdown report with findings as `file:line: RULE message`.

## Limits

Line-based reading of text. It never runs the analysed SQL. Use only on your own code.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
