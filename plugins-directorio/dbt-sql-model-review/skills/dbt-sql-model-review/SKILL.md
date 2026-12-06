---
name: dbt-sql-model-review
description: "Review dbt projects from files: layering, missing tests and docs, incremental config, SELECT * and costly joins in models and schema.yml. Use when reviewing dbt models or schema.yml before a merge."
---

# dbt SQL model review

Offline, read-only review of a dbt project folder. Claude never runs dbt, never connects to a warehouse and uses no network. Use on your own code only.

## When to use

- "Review my dbt model" with `models/*.sql` or `schema.yml` in scope.
- "This query is expensive."
- "A new incremental model appeared."

## When NOT to use

- Running dbt or the warehouse.
- OLTP schema and index design: use schema-index-design-review.
- Query plans from the warehouse: use the warehouse profiler.
- Defining which events to track: use analytics-tracking-plan.
- Warehouse cost commitments: use finops-savings-plan.

## Procedure

1. Read `dbt_project.yml`, every `models/**/*.sql` and the schema `.yml`/`.yaml` files.
2. Build a table of models from the SQL file names (without `.sql`) and from the `models:` entries (`- name:`) in the YAML files, with their tests and descriptions.
3. Apply the rules in [references/rules.md](references/rules.md). The mechanical ones are R01, R04 and R07.
4. Walk layer by layer: staging first, then marts.
5. Propose missing tests (`unique`, `not_null`) and descriptions.
6. Report as `file:line: RULE message`, grouped by layer, in a short Markdown list.

## Limits

Line-based heuristics; SQL is not parsed.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
