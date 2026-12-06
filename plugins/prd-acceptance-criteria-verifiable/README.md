# prd-acceptance-criteria-verifiable

Convert a PRD into user stories with Given/When/Then acceptance criteria, flagging vague terms and untestable requirements. Each criterion is checked for an observable outcome. File-only. Use when turning a PRD into user stories or checking that requirements are testable.

This plugin packages one Claude Code skill, `prd-acceptance-criteria-verifiable`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Convert a PRD into user stories with Given/When/Then acceptance criteria, flagging vague terms and untestable requirements.
- Each criterion is checked for an observable outcome.
- File-only.
- Best used when turning a PRD into user stories or checking that requirements are testable.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Turn this PRD into user stories with Given/When/Then criteria."
- "Which requirements here are vague or untestable?"
- "Make every criterion observable."

You can also invoke it directly as `/prd-acceptance-criteria-verifiable:prd-acceptance-criteria-verifiable`. The step-by-step workflow Claude follows is in `skills/prd-acceptance-criteria-verifiable/SKILL.md`.

## Scope and limits

- Writing the automated tests for the criteria: use go-test-craft or the test framework of your stack.
- Reviewing technical design: use design-doc-rfc-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/prd-acceptance-criteria-verifiable/scripts/vague.sh` - SK065-R01 (lite): vague terms without a figure within four...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install prd-acceptance-criteria-verifiable@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
