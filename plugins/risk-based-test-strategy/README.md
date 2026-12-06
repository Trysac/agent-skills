# risk-based-test-strategy

Build a risk-based test strategy: score modules by impact and likelihood, compare with existing tests and rank what to test first instead of chasing a coverage percentage. Use when deciding what to test first or setting a test strategy.

This plugin packages one Claude Code skill, `risk-based-test-strategy`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Build a risk-based test strategy: score modules by impact and likelihood, compare with existing tests and rank what to test first instead of chasing a coverage percentage.
- Best used when deciding what to test first or setting a test strategy.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Rank modules by risk to decide what to test first."
- "Build a test strategy that is not coverage-driven."
- "Compare my existing tests with module risk."

You can also invoke it directly as `/risk-based-test-strategy:risk-based-test-strategy`. The step-by-step workflow Claude follows is in `skills/risk-based-test-strategy/SKILL.md`.

## Scope and limits

- Writing the tests: use go-test-craft, characterization-tests or contract-testing-pact.
- Fixing flaky tests: use flaky-test-triage.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/risk-based-test-strategy/scripts/rank.awk` - Lite ranking: R01, R03, R06 (POSIX awk).
- `skills/risk-based-test-strategy/scripts/rank.sh` - Lite risk ranking: rules SK093-R01, SK093-R03, SK093-R06.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install risk-based-test-strategy@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
