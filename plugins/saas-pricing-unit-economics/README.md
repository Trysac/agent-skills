# saas-pricing-unit-economics

Compute gross margin, CAC/LTV and plan structure for a technical product from real infra and LLM costs in a costs file. Exact decimal math; all assumptions listed in the output. Use when pricing a technical product or checking its margin, CAC and LTV.

This plugin packages one Claude Code skill, `saas-pricing-unit-economics`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Compute gross margin, CAC/LTV and plan structure for a technical product from real infra and LLM costs in a costs file.
- Exact decimal math; all assumptions listed in the output.
- Best used when pricing a technical product or checking its margin, CAC and LTV.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Compute gross margin and CAC/LTV from this costs file."
- "Does our plan structure cover infra and LLM costs?"
- "List all assumptions behind these figures."

You can also invoke it directly as `/saas-pricing-unit-economics:saas-pricing-unit-economics`. The step-by-step workflow Claude follows is in `skills/saas-pricing-unit-economics/SKILL.md`.

## Scope and limits

- Optimizing LLM token spend itself: use llm-finops.
- Cutting cloud commitments: use finops-savings-plan.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/saas-pricing-unit-economics/scripts/margin.awk` - Lite checks for the costs file: SK061-R01, R02, R03, R06,...
- `skills/saas-pricing-unit-economics/scripts/margin.sh` - Lite checks (R01, R02, R03, R06, R07) of a costs file.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install saas-pricing-unit-economics@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
