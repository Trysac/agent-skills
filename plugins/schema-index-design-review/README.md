# schema-index-design-review

Review relational schemas (DDL files) and indexes against the queries you provide: missing keys and constraints, redundant or unusable indexes, type choices. Offline, file-based. Use when reviewing DDL or choosing indexes for a set of queries.

This plugin packages one Claude Code skill, `schema-index-design-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review relational schemas (DDL files) and indexes against the queries you provide: missing keys and constraints, redundant or unusable indexes, type choices.
- Offline, file-based.
- Best used when reviewing DDL or choosing indexes for a set of queries.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review this DDL for missing keys and redundant indexes."
- "Which indexes do these queries need?"
- "Do my foreign keys have supporting indexes?"

You can also invoke it directly as `/schema-index-design-review:schema-index-design-review`. The step-by-step workflow Claude follows is in `skills/schema-index-design-review/SKILL.md`.

## Scope and limits

- Tuning one slow query with its plan: use postgres-explain-review or mysql-explain-tuning.
- Rolling out the schema change safely: use zero-downtime-migrations.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/schema-index-design-review/scripts/review-ddl.awk` - review-ddl.awk - lite review of a DDL file.
- `skills/schema-index-design-review/scripts/review-ddl.sh` - Lite review of a DDL file (R01-R03).

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install schema-index-design-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
