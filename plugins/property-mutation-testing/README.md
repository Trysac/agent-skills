# property-mutation-testing

Guide property-based testing (jqwik, rapid, FsCheck) and mutation testing (PIT, Stryker.NET, go-mutesting): derive properties, configure tools and triage surviving mutants. Use to strengthen weak tests.

This plugin packages one Claude Code skill, `property-mutation-testing`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Guide property-based testing (jqwik, rapid, FsCheck) and mutation testing (PIT, Stryker.NET, go-mutesting): derive properties, configure tools and triage surviving mutants.
- Best used when Use to strengthen weak tests.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Derive properties for this function to use with jqwik."
- "Triage the surviving mutants in this PIT report."
- "Configure mutation testing for my Go module."

You can also invoke it directly as `/property-mutation-testing:property-mutation-testing`. The step-by-step workflow Claude follows is in `skills/property-mutation-testing/SKILL.md`.

## Scope and limits

- Code with no tests at all: start with characterization-tests or go-test-craft, then strengthen with properties and mutants.
- Spotting obviously empty or tautological tests: ai-test-reviewer finds those faster without running any tool.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/property-mutation-testing/scripts/survivors.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install property-mutation-testing@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
