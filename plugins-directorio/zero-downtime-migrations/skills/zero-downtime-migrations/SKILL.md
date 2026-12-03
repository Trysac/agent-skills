---
name: zero-downtime-migrations
description: "Review SQL migration files (Flyway, Liquibase, goose, sqlx) for blocking operations and plan expand/contract changes with no downtime. Claude reads the files; it never touches a live database. Use when reviewing a migration, adding a NOT NULL column, creating an index, or changing a schema under live traffic."
---

# Zero-downtime migrations

Review migration files before they run against a database with live traffic. Claude works on files only: it never connects to a database, never runs a migration and runs no program.

## When to use

- The user asks to review a migration or to "add a NOT NULL column".
- Files appear in `db/migration`, `migrations/`, or a Liquibase changelog.
- A statement uses `CREATE INDEX` without `CONCURRENTLY`, `ALTER COLUMN TYPE`, `RENAME` or `DROP`.
- A schema change is planned for a system that has active traffic.

## Procedure

1. Locate the migration files and detect the tool: Flyway (`V1__name.sql`), Liquibase (XML, YAML or formatted SQL), goose (`-- +goose Up`), sqlx (`0001_name.up.sql`). See [references/tools.md](references/tools.md) for what to review in each (for example only the Up section for goose, `.up.sql` for sqlx, skip Flyway `U` undo files).
2. Split each file into statements (on `;`, ignoring `--` comments and text inside string literals) and apply rules R01 to R05 below to every statement (Postgres dialect). Report at the line where the statement starts.
3. Classify every statement as safe, blocking, or destructive using [references/operations.md](references/operations.md); apply the manual rules R06 to R08 there as well.
4. Rewrite each blocking statement as expand, backfill and contract steps ([references/expand-contract.md](references/expand-contract.md)).
5. Propose the deploy order of code and schema: expand first, new code second, contract last.
6. Write the rollback of every step.
7. Re-check the rewritten statements and hand over the plan.

## Rules R01 to R05 (statement level, case-insensitive)

| Rule | Detects | Class | Exceptions |
| --- | --- | --- | --- |
| SK039-R01 | `CREATE [UNIQUE] INDEX` that is not `INDEX CONCURRENTLY` | blocking | index on a table created earlier in the same file |
| SK039-R02 | `ALTER TABLE ... ADD [COLUMN] col ... NOT NULL` with no `DEFAULT` (and not an ADD CONSTRAINT / CHECK / UNIQUE / PRIMARY / FOREIGN) | blocking | table created in the same file |
| SK039-R03 | `ALTER TABLE ... ALTER [COLUMN] col [SET DATA] TYPE ...` (table rewrite) | blocking | a change to `TEXT`; table created in the same file |
| SK039-R04 | `RENAME` (column or table) in `ALTER TABLE`, or `RENAME TABLE` | breaking | `RENAME CONSTRAINT` and `RENAME INDEX`; table created in the same file |
| SK039-R05 | `ALTER TABLE ... DROP COLUMN`, or `DROP TABLE` | destructive | table created in the same file |

A statement carrying (or preceded on the previous line by) a comment `zdm-ignore: R05` is a reviewed statement; do not report it, but mention it.

Manual rules R06 to R08 (constraints without `NOT VALID`, DDL plus bulk DML in one transaction, missing `lock_timeout`) are in the operations reference.

## Output

Report each finding as `file:line: SK039-Rnn message (class)` followed by a one-line fix. Then give the plan:

1. Expand: additive and safe changes (nullable column, `CONCURRENTLY` index).
2. Backfill: batched updates, small batches, pauses between batches.
3. Contract: drop or rename only after no code version uses the old shape.
4. Rollback note per step.

## Limits

- No database access: it cannot know table size or lock contention. Treat "blocking" as "can block on a large table".
- Dialect rules differ. The rules assume Postgres; check MySQL behavior by hand (see the operations reference).
- Liquibase XML or YAML is read by hand with the same table.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
