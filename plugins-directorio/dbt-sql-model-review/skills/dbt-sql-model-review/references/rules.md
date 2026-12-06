# dbt rules

| Id | Check | How to detect |
|---|---|---|
| SK075-R01 | Every model has at least one test | The model has no `tests:` or `data_tests:` key in its schema entry |
| SK075-R02 | Key columns have `unique` and `not_null` | Manual |
| SK075-R03 | Marts read staging with `ref()`, not `source()` | Manual |
| SK075-R04 | No `SELECT *` outside staging | In a SQL file whose path does not contain `/staging/`, a line (comments removed, lowercased) matching `select [distinct] [alias.]*` |
| SK075-R05 | Incremental models set `unique_key` and filter with `is_incremental()` | Manual |
| SK075-R06 | No `CROSS JOIN`; every join has `ON` or `USING` | Manual |
| SK075-R07 | Every model has a description | The model is not listed under `models:` in any schema file, or its entry has an empty `description` (a description nested under a column does not count) |

Report R01 and R07 at the SQL file (line 1) when the model is absent from schema files, otherwise at the schema entry line.
