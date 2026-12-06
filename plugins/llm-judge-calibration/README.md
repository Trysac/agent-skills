# llm-judge-calibration

Design LLM-as-judge rubrics and calibrate them against human labels: agreement (kappa), position and length bias checks, and guidance to revise criteria.

This plugin packages one Claude Code skill, `llm-judge-calibration`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Design LLM-as-judge rubrics and calibrate them against human labels: agreement (kappa), position and length bias checks, and guidance to revise criteria.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Calibrate my LLM judge against these human labels."
- "Compute Cohen's kappa between judge and human ratings."
- "Check my judge for position and length bias."

You can also invoke it directly as `/llm-judge-calibration:llm-judge-calibration`. The step-by-step workflow Claude follows is in `skills/llm-judge-calibration/SKILL.md`.

## Scope and limits

- No human labels yet: collect a labeled sample first; agreement cannot be computed without one.
- Building the golden case set and regression comparison: use skill-evals.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/llm-judge-calibration/scripts/agree.awk` - POSIX awk script for Lite LLM-judge agreement and Cohen's...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install llm-judge-calibration@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
