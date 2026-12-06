# mysql-explain-tuning

Interpret exported MySQL/MariaDB EXPLAIN output (tabular or JSON): full scans, filesort, temporary tables, poor key use; propose indexes and rewrites. Offline. Use when a MySQL or MariaDB query is slow and its EXPLAIN output is available.

This plugin packages one Claude Code skill, `mysql-explain-tuning`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Interpret exported MySQL/MariaDB EXPLAIN output (tabular or JSON): full scans, filesort, temporary tables, poor key use; propose indexes and rewrites.
- Offline.
- Best used when a MySQL or MariaDB query is slow and its EXPLAIN output is available.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Interpret this MySQL EXPLAIN output."
- "Why is there a filesort and temporary table?"
- "Propose an index for this slow query."

You can also invoke it directly as `/mysql-explain-tuning:mysql-explain-tuning`. The step-by-step workflow Claude follows is in `skills/mysql-explain-tuning/SKILL.md`.

## Scope and limits

- PostgreSQL plans: use postgres-explain-review.
- Running EXPLAIN or ANALYZE against a server: the skill is offline; export the output first.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/mysql-explain-tuning/scripts/explain-lite.awk` - explain-lite.awk: SK076-R01 to SK076-R03 on an exported...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install mysql-explain-tuning@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
