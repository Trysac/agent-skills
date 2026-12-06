# agents-md-by-stack

Generate a minimal, verified AGENTS.md for Go, Rust, JVM or .NET repos by reading the project: real build, test and lint commands, no generic filler. Use when creating or auditing agent context files.

This plugin packages one Claude Code skill, `agents-md-by-stack`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Generate a minimal, verified AGENTS.md for Go, Rust, JVM or .NET repos by reading the project: real build, test and lint commands, no generic filler.
- Best used when creating or auditing agent context files.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Generate an AGENTS.md for this Go repo using its real commands."
- "Audit my AGENTS.md against what the repo actually runs."
- "Write minimal agent instructions for this Gradle project."

You can also invoke it directly as `/agents-md-by-stack:agents-md-by-stack`. The step-by-step workflow Claude follows is in `skills/agents-md-by-stack/SKILL.md`.

## Scope and limits

- Stacks other than Go, Rust, JVM and .NET: detection does not cover them, so the output would be filler.
- Shortening an existing long AGENTS.md or CLAUDE.md: use agent-docs-compressor.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/agents-md-by-stack/scripts/detect.sh`
- `skills/agents-md-by-stack/scripts/verify.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** The repository you pass; `verify.sh` also runs the skill's own `detect.sh` from the same folder.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install agents-md-by-stack@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
