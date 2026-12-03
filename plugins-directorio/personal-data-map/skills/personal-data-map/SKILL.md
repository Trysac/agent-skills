---
name: personal-data-map
description: "Map personal data in SQL schemas: read CREATE TABLE statements, classify columns by name, flag special categories and tables linked to people by foreign keys. Claude reads the schema file; it never connects to a database. Use when the user asks for a personal data inventory or privacy review of a schema."
---

# Personal data map

Builds an inventory of personal data from SQL DDL alone. Claude reads a schema file, never connects to a database, makes no network calls and runs no program.

## When to use

- The user wants to know which tables and columns of a schema hold personal data.
- Preparing a privacy review or a data inventory from migrations or a `schema.sql` dump.
- Checking whether a schema stores special-category data (health, religion, biometrics and similar).

## Procedure

1. Locate the schema as one SQL file (a dump, or migrations concatenated in order). Only `CREATE [TEMPORARY] TABLE [IF NOT EXISTS] [schema.]name (...)` statements are read, with column-level and table-level `REFERENCES` / `FOREIGN KEY`; other statements (for example `ALTER TABLE ... ADD COLUMN`) are not applied, so say so if migrations alter tables.
2. For each column, split the name into lower-case tokens (at `_`, `-`, spaces and camelCase boundaries) and classify it with the priority table in [references/rules.md](references/rules.md): the first matching category wins (special_category, direct_identifier, name, date_of_birth, contact_address, online_identifier, financial, location). A phrase matches only when its tokens appear contiguously (`user_email_verified` matches `email`; `emailing` does not).
3. Assign each table a role: `subject` (has a direct_identifier or name column), `linked` (not a subject, but its foreign keys reach a subject table; give the shortest path as `via`), or `none`. Table names compare case-insensitively and a schema prefix is ignored.
4. List every table with a `special_category` column separately, whatever its role.
5. Review with the user using [references/review-checklist.md](references/review-checklist.md): classification uses column names only, so some columns are missed and some are matched by coincidence. Record corrections by hand and why.
6. Present a Markdown table `Table | Column | Category | Role` (tables in order of appearance, unclassified columns omitted), the special-category tables, and the limits. This output supports an inventory; it is not legal advice or a compliance determination.

## Limits

Classification uses column names only, never data values. Free-text columns can hold personal data of any kind. Logs, backups, files, caches and third-party systems are not visible in DDL. Very large schemas should be mapped in sections; say what was covered.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
