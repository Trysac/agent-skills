# cloud-finops-iac-pack

Orchestrates a cloud cost and infrastructure review: savings plan, IaC cost impact, backup and DR runbook, Well-Architected IaC review and Helm chart review. Use when the user asks for an integral review of cloud spend and infrastructure-as-code together.

This plugin packages one Claude Code skill, `cloud-finops-iac-pack`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

This skill is an orchestrator: it routes work to component skills that are published as separate plugins in this marketplace, so install the ones you want to use alongside it.

## What it does

- Orchestrates a cloud cost and infrastructure review: savings plan, IaC cost impact, backup and DR runbook, Well-Architected IaC review and Helm chart review.
- Best used when the user asks for an integral review of cloud spend and infrastructure-as-code together.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Do an integral review of cloud spend and infrastructure code."
- "Which cost and IaC artifacts does this folder hold?"
- "Combine savings, DR and Well-Architected reviews."

You can also invoke it directly as `/cloud-finops-iac-pack:cloud-finops-iac-pack`. The step-by-step workflow Claude follows is in `skills/cloud-finops-iac-pack/SKILL.md`.

## Scope and limits

- Only one concern: call finops-savings-plan, iac-cost-impact-review or helm-chart-review directly.
- LLM spend: use llm-finops.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/cloud-finops-iac-pack/scripts/detect.sh` - Inventory of cloud cost and IaC artifacts under one folder.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only file names under the folder you pass; `detect.sh` never reads file contents.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install cloud-finops-iac-pack@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
