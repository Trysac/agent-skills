# deploy-plan-rollback

Generate and validate canary or blue/green deployment plans with traffic steps, metric gates, bake times and explicit rollback criteria, including database migration order. File-only.

This plugin packages one Claude Code skill, `deploy-plan-rollback`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Generate and validate canary or blue/green deployment plans with traffic steps, metric gates, bake times and explicit rollback criteria, including database migration order.
- File-only.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Write a canary deployment plan with metric gates and rollback criteria."
- "Validate my blue/green plan."
- "In what order should the database migration and deploy run?"

You can also invoke it directly as `/deploy-plan-rollback:deploy-plan-rollback`. The step-by-step workflow Claude follows is in `skills/deploy-plan-rollback/SKILL.md`.

## Scope and limits

- Classifying the risk of a single pull request: use pr-risk-rollback.
- Writing the migration itself: use zero-downtime-migrations.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/deploy-plan-rollback/scripts/check.awk` - POSIX awk validator for deploy-plan-rollback Lite...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install deploy-plan-rollback@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
