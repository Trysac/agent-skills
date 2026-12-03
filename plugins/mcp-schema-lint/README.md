# mcp-schema-lint

Lint a saved MCP tools/list JSON file for invalid tool names, weak descriptions, untyped input schema parameters and token bloat. Use when reviewing, auditing or fixing MCP tool definitions before release or in CI.

This plugin packages one Claude Code skill, `mcp-schema-lint`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Lints a saved MCP tools/list JSON file against ten rules.
- Flags invalid tool names, weak descriptions, untyped input schema parameters and token bloat.
- Supports JSON output, a strict mode, a config file and a per-tool token limit.
- Reads a local file only and never connects to a server.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Lint my MCP tool definitions."
- "Why do agents pick the wrong tool from my server?"
- "Check my tools/list output before release."

You can also invoke it directly as `/mcp-schema-lint:mcp-schema-lint`. The step-by-step workflow Claude follows is in `skills/mcp-schema-lint/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/mcp-schema-lint/scripts/lint_tools.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.8 or newer. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the tools JSON file (and optional config file) you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install mcp-schema-lint@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
