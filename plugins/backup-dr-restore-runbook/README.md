# backup-dr-restore-runbook

Write and validate backup and disaster recovery runbooks from an inventory file: RPO/RTO per system, restore steps, test cadence, gaps between backup frequency and RPO. Offline. Use when writing a disaster recovery plan or checking backups against RPO and RTO.

This plugin packages one Claude Code skill, `backup-dr-restore-runbook`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Write and validate backup and disaster recovery runbooks from an inventory file: RPO/RTO per system, restore steps, test cadence, gaps between backup frequency and RPO.
- Offline.
- Best used when writing a disaster recovery plan or checking backups against RPO and RTO.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Write a DR runbook from this inventory."
- "Do my backups meet the RPO?"
- "Which systems have no tested restore?"

You can also invoke it directly as `/backup-dr-restore-runbook:backup-dr-restore-runbook`. The step-by-step workflow Claude follows is in `skills/backup-dr-restore-runbook/SKILL.md`.

## Scope and limits

- Running a restore test: the skill writes and validates runbooks offline; drills are run by your team.
- Service SLOs and alerting: use sre-runbooks-slo.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/backup-dr-restore-runbook/scripts/check-inventory.sh` - Lite checks SK081-R02, SK081-R05 and SK081-R06 on an...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install backup-dr-restore-runbook@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
