# ai-test-reviewer

Review AI-generated tests for empty assertions, tautologies, tests that only verify mocks and fake coverage. Use when auditing JUnit, Kotest, MockK, Mockito or Go tests before merging.

This plugin packages one Claude Code skill, `ai-test-reviewer`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Finds tests that pass whatever the code does: empty assertions, values compared with themselves, tests that only verify mocks.
- Scans JUnit, Kotest, MockK, Mockito, Go, TypeScript and JavaScript test files.
- Provides a checklist for the rules the script cannot see.
- Guides replacing weak tests with real assertions or deleting them.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review the tests the assistant just wrote."
- "Are these tests real or just coverage?"
- "Audit these Mockito tests before I merge."

You can also invoke it directly as `/ai-test-reviewer:ai-test-reviewer`. The step-by-step workflow Claude follows is in `skills/ai-test-reviewer/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/ai-test-reviewer/scripts/scan.awk`
- `skills/ai-test-reviewer/scripts/scan.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the test files or directories you name. They do not search outside the paths you give them.

**Files written.** It never modifies or creates files in your project. It uses a temporary file or directory created with `mktemp` for intermediate output and removes it on exit; results are printed to standard output.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install ai-test-reviewer@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
