# ef-core-migrations-review

Review EF Core migrations and LINQ queries in source files: destructive operations, N+1 patterns, client-side evaluation, missing indexes and AsNoTracking. Static, offline. Use when adding an EF Core migration or a LINQ query is slow.

This plugin packages one Claude Code skill, `ef-core-migrations-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review EF Core migrations and LINQ queries in source files: destructive operations, N+1 patterns, client-side evaluation, missing indexes and AsNoTracking.
- Static, offline.
- Best used when adding an EF Core migration or a LINQ query is slow.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review this EF Core migration for destructive operations."
- "Find N+1 and client-side evaluation in these queries."
- "Where should I add AsNoTracking?"

You can also invoke it directly as `/ef-core-migrations-review:ef-core-migrations-review`. The step-by-step workflow Claude follows is in `skills/ef-core-migrations-review/SKILL.md`.

## Scope and limits

- Migrations in Flyway, Liquibase, goose or sqlx: use zero-downtime-migrations.
- A plan from a real database: use postgres-explain-review or mysql-explain-tuning with the exported EXPLAIN.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/ef-core-migrations-review/scripts/scan.sh` - Lite EF Core review: SK074-R01, SK074-R04, SK074-R06.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install ef-core-migrations-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
