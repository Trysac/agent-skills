# dbt-sql-model-review

Review dbt projects from files: layering, missing tests and docs, incremental config, SELECT *, costly joins. Offline static check of models and schema.yml. Use when reviewing dbt models or schema.yml before a merge.

This plugin packages one Claude Code skill, `dbt-sql-model-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review dbt projects from files: layering, missing tests and docs, incremental config, SELECT *, costly joins.
- Offline static check of models and schema.yml.
- Best used when reviewing dbt models or schema.yml before a merge.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review my dbt models for missing tests and docs."
- "Where is SELECT * used outside staging?"
- "Check incremental configuration."

You can also invoke it directly as `/dbt-sql-model-review:dbt-sql-model-review`. The step-by-step workflow Claude follows is in `skills/dbt-sql-model-review/SKILL.md`.

## Scope and limits

- Running dbt or the warehouse: the review is static and never executes models.
- OLTP schema and index design: use schema-index-design-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/dbt-sql-model-review/scripts/review.awk` - Lite dbt review: SK075-R01 (no tests), SK075-R04 (SELECT *...
- `skills/dbt-sql-model-review/scripts/review.sh` - Lite offline review of a dbt project: rules SK075-R01,...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install dbt-sql-model-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
