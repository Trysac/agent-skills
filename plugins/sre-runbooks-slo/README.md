# sre-runbooks-slo

Write incident runbooks and define SLOs; generate Prometheus multi-window burn-rate alert and recording rules from a YAML SLO, with runbook links and validation. File-only, no metrics access.

This plugin packages one Claude Code skill, `sre-runbooks-slo`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Write incident runbooks and define SLOs; generate Prometheus multi-window burn-rate alert and recording rules from a YAML SLO, with runbook links and validation.
- File-only, no metrics access.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Generate burn-rate alert rules from this SLO YAML."
- "Write an incident runbook for this service."
- "Validate my SLO definition."

You can also invoke it directly as `/sre-runbooks-slo:sre-runbooks-slo`. The step-by-step workflow Claude follows is in `skills/sre-runbooks-slo/SKILL.md`.

## Scope and limits

- LLM-specific incidents (hallucination, cost spike, stuck agent): use llm-incident-runbook.
- Backup and restore procedures: use backup-dr-restore-runbook.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/sre-runbooks-slo/scripts/burn.awk` - POSIX awk validator and simple burn-rate rule calculator...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install sre-runbooks-slo@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
