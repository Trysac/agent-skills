# flaky-test-triage

Diagnose flaky Java tests by cause: timing, shared state, ordering, randomness, time and I/O. Reads test sources and returns causes with minimal fixes. Does not run tests. Use when a Java test fails intermittently.

This plugin packages one Claude Code skill, `flaky-test-triage`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Diagnose flaky Java tests by cause: timing, shared state, ordering, randomness, time and I/O.
- Reads test sources and returns causes with minimal fixes.
- Does not run tests.
- Best used when a Java test fails intermittently.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Why does this Java test fail intermittently?"
- "Find shared state and timing issues in these tests."
- "Suggest the minimal fix for each cause."

You can also invoke it directly as `/flaky-test-triage:flaky-test-triage`. The step-by-step workflow Claude follows is in `skills/flaky-test-triage/SKILL.md`.

## Scope and limits

- Running tests repeatedly to prove flakiness: the skill reads sources and does not run tests; use your CI rerun data.
- Tests in languages other than Java: the patterns target Java tests.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/flaky-test-triage/scripts/triage-lite.awk` - Lite rules R01 to R03.
- `skills/flaky-test-triage/scripts/triage-lite.sh` - Lite triage: rules SK091-R01 to SK091-R03 with awk, no...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install flaky-test-triage@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
