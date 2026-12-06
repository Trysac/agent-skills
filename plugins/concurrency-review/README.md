# concurrency-review

Review concurrency in Go, Java/JVM and C# async: goroutine leaks, deadlocks, data races, async void, blocking calls and pinned virtual threads. Use when reviewing concurrent code or debugging hangs.

This plugin packages one Claude Code skill, `concurrency-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review concurrency in Go, Java/JVM and C# async: goroutine leaks, deadlocks, data races, async void, blocking calls and pinned virtual threads.
- Best used when reviewing concurrent code or debugging hangs.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review this Go service for goroutine leaks and data races."
- "Why might this Java code deadlock?"
- "Check this C# code for async void and blocking calls."

You can also invoke it directly as `/concurrency-review:concurrency-review`. The step-by-step workflow Claude follows is in `skills/concurrency-review/SKILL.md`.

## Scope and limits

- Proving the absence of races: run the Go race detector (`go test -race`), Java thread sanitizers or load tests; this review is static.
- Rust async code on Tokio: use rust-async-tokio.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/concurrency-review/scripts/scan.sh` - Lite POSIX concurrency scanner covering SK013-R02,...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install concurrency-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
