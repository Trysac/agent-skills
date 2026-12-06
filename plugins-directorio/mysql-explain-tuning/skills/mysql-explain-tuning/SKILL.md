---
name: mysql-explain-tuning
description: "Interpret exported MySQL or MariaDB EXPLAIN output (tabular or JSON): full scans, filesort, temporary tables and poor key use, and propose indexes and rewrites. Use when a MySQL or MariaDB query is slow and its EXPLAIN output is available."
---

# MySQL EXPLAIN tuning

Interpret exported MySQL or MariaDB EXPLAIN output (tabular or `FORMAT=JSON`) and propose indexes and rewrites. Claude works offline on the output you paste or save; it never runs SQL.

## When to use

- "Here is the EXPLAIN of my slow MySQL or MariaDB query."
- A slow log entry with its plan.
- A plan showing `Using filesort`, `Using temporary` or `type: ALL`.

## When NOT to use

- PostgreSQL plans: use postgres-explain-review.
- Running EXPLAIN against a server.
- Rolling out the proposed index on a large table: use zero-downtime-migrations and check online DDL support by hand.
- Designing a whole schema and its indexes: use schema-index-design-review.
- Server configuration tuning (buffer pool, connections).

## Procedure

1. Get the EXPLAIN output and the query.
2. Read each table row (tabular: columns `type`, `rows`, `Extra`; JSON: `access_type`, `rows_examined_per_scan`, `using_filesort`, `using_temporary_table`; MariaDB JSON uses `filesort` and `temporary_table`).
3. Report findings per table as `file:line: RULE message`:
   - SK076-R01: `type: ALL` on a table with 10000 or more estimated rows.
   - SK076-R02: `Using filesort`.
   - SK076-R03: `Using temporary`.
4. Use [references/reading-explain.md](references/reading-explain.md) for the other columns.
5. Propose an index with an explicit column order: equality columns, then one range column, then ORDER BY columns.
6. Propose a rewrite when an index is not enough (no functions on indexed columns, sort fewer rows).
7. Say that validating the change needs a new EXPLAIN from the user.

## Limits

Rules R04 to R06 (for example join order and key length) are judgement calls from the reading guide.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
