# finops-savings-plan

Turn a cloud billing CSV export and a resource inventory file into a prioritized savings plan: rightsizing, reservations, scheduled shutdown, idle resources, with monthly savings estimates. Offline. Use when reducing a cloud bill from a billing export and resource inventory.

This plugin packages one Claude Code skill, `finops-savings-plan`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Turn a cloud billing CSV export and a resource inventory file into a prioritized savings plan: rightsizing, reservations, scheduled shutdown, idle resources, with monthly savings estimates.
- Offline.
- Best used when reducing a cloud bill from a billing export and resource inventory.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Build a savings plan from this billing CSV and inventory."
- "Which resources are idle or untagged?"
- "What would rightsizing save per month?"

You can also invoke it directly as `/finops-savings-plan:finops-savings-plan`. The step-by-step workflow Claude follows is in `skills/finops-savings-plan/SKILL.md`.

## Scope and limits

- The cost of a pending Terraform change: use iac-cost-impact-review.
- LLM API spend: use llm-finops.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/finops-savings-plan/scripts/check.sh`
- `skills/finops-savings-plan/scripts/idle-untagged.awk`
- `skills/finops-savings-plan/scripts/sum-by-service.awk`
- `skills/finops-savings-plan/scripts/sum-by-service.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install finops-savings-plan@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
