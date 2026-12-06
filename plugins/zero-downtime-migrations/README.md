# zero-downtime-migrations

Review SQL migration files (Flyway, Liquibase, goose, sqlx) for blocking operations and plan expand/contract changes with no downtime. Works on files only, never on a live database. Use when a pull request adds or changes database migration files.

This plugin packages one Claude Code skill, `zero-downtime-migrations`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Reviews SQL migration files (Flyway, Liquibase, goose, sqlx) for blocking operations.
- Plans expand/contract changes so deployments need no downtime.
- Includes references for operations, expand/contract and tooling.
- Works on files only and never connects to a database.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Is this migration safe for zero downtime?"
- "Plan an expand/contract change to rename this column."
- "Review my Flyway migrations for blocking locks."

You can also invoke it directly as `/zero-downtime-migrations:zero-downtime-migrations`. The step-by-step workflow Claude follows is in `skills/zero-downtime-migrations/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/zero-downtime-migrations/scripts/scan.awk`
- `skills/zero-downtime-migrations/scripts/scan.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the SQL files you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install zero-downtime-migrations@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
