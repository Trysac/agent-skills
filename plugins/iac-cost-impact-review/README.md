# iac-cost-impact-review

Estimate the monthly cost impact of a Terraform plan JSON (terraform show -json) using a local price table: added, changed, removed resources and costly items. Offline. Use when a Terraform plan changes resources and its monthly cost impact is needed.

This plugin packages one Claude Code skill, `iac-cost-impact-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Estimate the monthly cost impact of a Terraform plan JSON (terraform show -json) using a local price table: added, changed, removed resources and costly items.
- Offline.
- Best used when a Terraform plan changes resources and its monthly cost impact is needed.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Estimate the monthly cost impact of this Terraform plan."
- "Which new resources have a fixed recurring cost?"
- "Summarize resource types changed in this plan."

You can also invoke it directly as `/iac-cost-impact-review:iac-cost-impact-review`. The step-by-step workflow Claude follows is in `skills/iac-cost-impact-review/SKILL.md`.

## Scope and limits

- Delete and replace risks in the plan: use terraform-plan-review.
- Exact invoice figures: estimates come from a local price table that you keep current.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/iac-cost-impact-review/scripts/fixed-cost.sh` - SK080-R03 (lite): flag created resources with a fixed...
- `skills/iac-cost-impact-review/scripts/types-summary.sh` - Lite helper: count resource types in a plan JSON without jq.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install iac-cost-impact-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
