---
name: postgres-explain-review
description: "Review PostgreSQL SQL and exported EXPLAIN (ANALYZE, JSON or text) plans: seq scans, bad row estimates, missing indexes, sorts and join choices. Use when a PostgreSQL query is slow or a plan needs interpretation."
---

# PostgreSQL EXPLAIN review

Offline review of PostgreSQL 14-17 `EXPLAIN` plans (JSON or text) and `.sql` query files. Claude works on local files only and never connects to a database. Show the arithmetic for row estimates and self times.

## When to use

- "Why is this PostgreSQL query slow?" with an EXPLAIN plan or `.sql` file.
- Plans showing `Seq Scan`, `Rows Removed by Filter`, `Nested Loop` or `Sort Method: external`.
- "Recommend indexes for this slow query."

## When NOT to use

- MySQL or MariaDB plans: use mysql-explain-tuning.
- Migrations that lock tables: use zero-downtime-migrations.
- Designing indexes and keys before queries exist: use schema-index-design-review.
- Live diagnosis: run EXPLAIN (ANALYZE) yourself and export the result.
- N+1 patterns in ORM code: use spring-boot3-review or dotnet-modern.

## Procedure

1. Get the exported plan (JSON or text) and optionally the `.sql` query.
2. Read each plan node (`"Node Type"` in JSON, lines with `(cost=` in text) and apply rules SK040-R01 to R07 from [references/rules.md](references/rules.md). Report `file:line: RULE message`.
3. Compare estimated rows (`Plan Rows`, `rows=`) with actual rows (`Actual Rows`) per node using the ratio formula.
4. Compute exclusive self time per node and rank nodes to find the true bottleneck.
5. Propose a targeted index or rewrite and explain why it addresses the bottleneck.
6. Ask the user to re-run `EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)` after the change and compare.
7. Summarize trade-offs: write amplification, index size, maintenance overhead.

## Limits

An unreadable plan (no nodes found) is an input error: say so.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
