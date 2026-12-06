# api-hallucination-check

Verify that APIs used in changed Go, Rust or Java code exist with the same signature in the project and its local dependency sources, offline. Use before trusting generated calls to libraries.

This plugin packages one Claude Code skill, `api-hallucination-check`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Verify that APIs used in changed Go, Rust or Java code exist with the same signature in the project and its local dependency sources, offline.
- Best used when before trusting generated calls to libraries.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Verify that the library calls in this change really exist."
- "Check the generated Rust code uses real function signatures."
- "Do these imported Go symbols exist in my dependencies?"

You can also invoke it directly as `/api-hallucination-check:api-hallucination-check`. The step-by-step workflow Claude follows is in `skills/api-hallucination-check/SKILL.md`.

## Scope and limits

- Checking whether a package or module exists in a registry: use hallucinated-dependency-check.
- Languages other than Go, Rust and Java: the symbol search does not cover them.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/api-hallucination-check/scripts/find-sym.sh` - POSIX offline symbol and manifest verifier for Go, Rust,...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install api-hallucination-check@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
