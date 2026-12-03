# diff-coverage

Measure test coverage of only the lines a change adds, by joining a unified diff with a Cobertura XML or coverage.py JSON report. Use when asked for diff coverage, patch coverage, or whether the new lines of a PR are tested.

This plugin packages one Claude Code skill, `diff-coverage`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Measures test coverage of only the lines a change adds.
- Joins a unified diff with a Cobertura XML or coverage.py JSON report.
- Lists the added lines that have no test and supports a minimum-percentage gate for CI.
- Never runs git: you supply the diff and the report.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "What is the diff coverage of this branch?"
- "Are the new lines of this PR tested?"
- "Fail CI if less than 80 percent of changed lines are covered."

You can also invoke it directly as `/diff-coverage:diff-coverage`. The step-by-step workflow Claude follows is in `skills/diff-coverage/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/diff-coverage/scripts/diff_coverage.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.10 or newer. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the diff and coverage report files you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install diff-coverage@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
