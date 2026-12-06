# agent-docs-compressor

Compress SKILL.md, AGENTS.md and CLAUDE.md without losing instructions: find redundancy, move rare detail into references/ with progressive disclosure, and produce a verifiable diff. Use when context files are long.

This plugin packages one Claude Code skill, `agent-docs-compressor`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Measures a context file (SKILL.md, AGENTS.md, CLAUDE.md) and reports repeated lines and over-long sections.
- Guides an instruction inventory so no instruction is lost while shortening.
- Moves rarely needed detail into references/ files with progressive disclosure.
- Shows a diff and the token saving, and applies changes only after you approve.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Compress my CLAUDE.md without losing rules."
- "My SKILL.md is too long, move parts to references/."
- "Remove redundancy from AGENTS.md."

You can also invoke it directly as `/agent-docs-compressor:agent-docs-compressor`. The step-by-step workflow Claude follows is in `skills/agent-docs-compressor/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/agent-docs-compressor/scripts/analyze.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the Markdown file you name. They do not search outside the paths you give them.

**Files written.** It never modifies or creates files in your project. It uses a temporary file or directory created with `mktemp` for intermediate output and removes it on exit; results are printed to standard output.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install agent-docs-compressor@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
