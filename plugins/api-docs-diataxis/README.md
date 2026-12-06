# api-docs-diataxis

Structure API docs into Diataxis quadrants (tutorial, how-to, reference, explanation) and check that every example matches the OpenAPI spec or code. File-only, no network. Use when documenting an API or reorganizing existing API docs.

This plugin packages one Claude Code skill, `api-docs-diataxis`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Structure API docs into Diataxis quadrants (tutorial, how-to, reference, explanation) and check that every example matches the OpenAPI spec or code.
- File-only, no network.
- Best used when documenting an API or reorganizing existing API docs.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Reorganize my API docs into Diataxis quadrants."
- "Check that every example matches the OpenAPI spec."
- "Which docs gaps exist in this folder?"

You can also invoke it directly as `/api-docs-diataxis:api-docs-diataxis`. The step-by-step workflow Claude follows is in `skills/api-docs-diataxis/SKILL.md`.

## Scope and limits

- Detecting breaking changes between two API versions: use api-breaking-change-policy.
- Designing tool definitions for agents: use mcp-tool-design.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/api-docs-diataxis/scripts/list-gaps.sh` - list-gaps.sh <docs-dir>: reports SK054-R02, SK054-R06 and...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install api-docs-diataxis@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
