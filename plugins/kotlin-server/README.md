# kotlin-server

Write and review server-side Kotlin: structured concurrency, cancellation, Flow, dispatchers, Ktor and Spring coroutines. Use when editing suspend functions, scopes or Flow pipelines.

This plugin packages one Claude Code skill, `kotlin-server`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Write and review server-side Kotlin: structured concurrency, cancellation, Flow, dispatchers, Ktor and Spring coroutines.
- Best used when editing suspend functions, scopes or Flow pipelines.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review these suspend functions for structured concurrency issues."
- "Is cancellation handled correctly in this Flow pipeline?"
- "Check dispatcher usage in my Ktor service."

You can also invoke it directly as `/kotlin-server:kotlin-server`. The step-by-step workflow Claude follows is in `skills/kotlin-server/SKILL.md`.

## Scope and limits

- Kotlin Android or Compose UI code: use android-compose-review.
- Messaging reliability (outbox, idempotent consumers): use outbox-idempotency.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/kotlin-server/scripts/scan.awk`
- `skills/kotlin-server/scripts/scan.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install kotlin-server@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
