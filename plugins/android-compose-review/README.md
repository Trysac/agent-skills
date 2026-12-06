# android-compose-review

Review Jetpack Compose code: recomposition, state hoisting, side effects, lifecycle-aware collection, lazy lists and accessibility. Use on .kt composables and ViewModels. Use when reviewing Jetpack Compose composables and ViewModels in .kt files.

This plugin packages one Claude Code skill, `android-compose-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review Jetpack Compose code: recomposition, state hoisting, side effects, lifecycle-aware collection, lazy lists and accessibility.
- Best used when on .kt composables and ViewModels.
- Best used when reviewing Jetpack Compose composables and ViewModels in .kt files.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review these composables for recomposition problems."
- "Is state hoisted correctly in this screen?"
- "Check lazy lists and lifecycle-aware collection."

You can also invoke it directly as `/android-compose-review:android-compose-review`. The step-by-step workflow Claude follows is in `skills/android-compose-review/SKILL.md`.

## Scope and limits

- XML View-based Android UI: the rules target Compose.
- Kotlin server code: use kotlin-server.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/android-compose-review/scripts/scan.awk` - Line-based heuristics for the eight android-compose-review...
- `skills/android-compose-review/scripts/scan.sh` - Scans .kt files with scan.awk and prints file:line: RULE...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install android-compose-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
