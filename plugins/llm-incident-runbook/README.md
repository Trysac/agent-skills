# llm-incident-runbook

Triage LLM app incidents with a runbook (hallucination, cost spike, rate limit, stuck agent) and write a post-mortem of a failed agent run: timeline, root cause, actions. Use when an LLM feature misbehaves in production or an agent run fails.

This plugin packages one Claude Code skill, `llm-incident-runbook`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Triage LLM app incidents with a runbook (hallucination, cost spike, rate limit, stuck agent) and write a post-mortem of a failed agent run: timeline, root cause, actions.
- Best used when an LLM feature misbehaves in production or an agent run fails.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Our LLM feature is hallucinating in production, triage it."
- "Write a post-mortem for this failed agent run."
- "We have a cost spike, walk me through the runbook."

You can also invoke it directly as `/llm-incident-runbook:llm-incident-runbook`. The step-by-step workflow Claude follows is in `skills/llm-incident-runbook/SKILL.md`.

## Scope and limits

- Defining SLOs and burn-rate alerts before incidents happen: use sre-runbooks-slo.
- Incidents in non-LLM infrastructure (databases, Kubernetes, networking): use your service runbooks or sre-runbooks-slo.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/llm-incident-runbook/scripts/timeline.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install llm-incident-runbook@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
