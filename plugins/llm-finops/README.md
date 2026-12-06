# llm-finops

Analyze LLM usage and cost from exported logs: cache hit rate, batch candidates, model-per-task fit, budgets and alert thresholds, with exact decimal arithmetic. Use when a team needs to cut or forecast LLM API spend from exported usage logs.

This plugin packages one Claude Code skill, `llm-finops`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Analyze LLM usage and cost from exported logs: cache hit rate, batch candidates, model-per-task fit, budgets and alert thresholds, with exact decimal arithmetic.
- Best used when a team needs to cut or forecast LLM API spend from exported usage logs.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Analyze this usage log: what is our cache hit rate and cost per model?"
- "Which calls are good batch candidates?"
- "Set budgets and alert thresholds for our LLM spend."

You can also invoke it directly as `/llm-finops:llm-finops`. The step-by-step workflow Claude follows is in `skills/llm-finops/SKILL.md`.

## Scope and limits

- Cloud infrastructure spend (compute, storage, commitments): use finops-savings-plan or iac-cost-impact-review.
- Pricing your own SaaS product: use saas-pricing-unit-economics.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/llm-finops/scripts/check-lite.sh`
- `skills/llm-finops/scripts/cost.awk` - POSIX awk script for llm-finops Lite: computes exact...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install llm-finops@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
