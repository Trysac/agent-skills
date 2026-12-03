# error-handling-review

Review error handling in Go (errors.Is/As, wrapping), Rust (Result, thiserror, anyhow, unwrap) and Kotlin (Result, exceptions, coroutines). Use when reviewing or writing error paths, or removing panics.

This plugin packages one Claude Code skill, `error-handling-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Reviews error handling in Go, Rust and Kotlin source files.
- Flags swallowed errors, broken error chains, unguarded panics and silent exception handlers with a POSIX scan script.
- Provides idiomatic fixes: errors.Is/As and wrapping in Go, Result and thiserror/anyhow in Rust, exceptions and coroutines in Kotlin.
- Guides adding tests for the error paths.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review the error handling in this Go package."
- "Remove the unwrap calls from my Rust code."
- "Audit the catch blocks and runCatching in this Kotlin module."

You can also invoke it directly as `/error-handling-review:error-handling-review`. The step-by-step workflow Claude follows is in `skills/error-handling-review/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/error-handling-review/scripts/scan.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the source files or directories you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install error-handling-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
