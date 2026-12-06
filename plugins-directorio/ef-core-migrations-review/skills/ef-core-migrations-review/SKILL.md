---
name: ef-core-migrations-review
description: "Review EF Core migrations and LINQ queries in source files: destructive operations, N+1 patterns, client-side evaluation, missing indexes and AsNoTracking. Use when adding an EF Core migration or when a LINQ query is slow."
---

# EF Core migrations review

Review EF Core migrations and LINQ queries in source files, statically. Claude reads `.cs` files (skip `bin`, `obj`); it never connects to a database. Use on your own code only.

## When to use

- "I added or generated a migration (files under Migrations/)."
- "A query is slow or the logs show N+1."
- "Review this DbContext or repository."

## When NOT to use

- Migrations in Flyway, Liquibase, goose or sqlx: use zero-downtime-migrations.
- A plan from a real database: use postgres-explain-review or mysql-explain-tuning.
- General .NET code review: use dotnet-modern.
- Porting from EF6 on .NET Framework: use dotnet-framework-to-net8-migration.
- Confirming client-side evaluation at runtime: check EF Core logs.

## Procedure

1. Locate `Migrations/*.cs` and the query code.
2. Apply the three mechanical rules (comment lines ignored):
   - SK074-R01: in a migration `Up` method, a `.DropTable(` or `.DropColumn(` with no line containing "backup" or "archive" in `Up`. Report at the drop line.
   - SK074-R04: a `.ToList()`, `.ToArray()`, `.AsEnumerable()` or `.ToListAsync()` immediately followed by `.Where(`: the filter runs on the client.
   - SK074-R06: a migration (file mentions `MigrationBuilder`) with an `Up` but no `Down`, or with an empty `Down` body.
3. Walk the rest of [references/checklist.md](references/checklist.md) by judgement.
4. Classify each finding: destructive, performance or correctness.
5. For destructive changes propose a two-step expand/contract migration.
6. For query findings suggest `Include`, a projection or `AsNoTracking`.
7. Write a short Markdown report as `file:line: RULE message`.

## Limits

Heuristic; read every finding in context.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
