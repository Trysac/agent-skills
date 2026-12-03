# mcp-schema-lint

Review a saved MCP tools/list JSON file for invalid tool names, weak descriptions, untyped input schema parameters and token bloat using ten written rules. Claude reads the file and reports findings with JSON pointers. Use when reviewing, auditing or fixing MCP tool definitions.

This plugin packages one Claude skill, `mcp-schema-lint`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Checks tool names for format, portability and duplicates.
- Checks descriptions for presence and quality, and input schemas for object root, defined required entries, parameter types and parameter descriptions.
- Estimates the token cost of each tool and of the whole list against budgets.
- Reports findings as JSON pointers and proposes fixes.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review this tools.json from my MCP server."
- "Why does my client reject these tool names?"
- "Cut the token size of my MCP tool definitions without losing information."

You can also invoke it directly as `/mcp-schema-lint:mcp-schema-lint`. The step-by-step procedure Claude follows is in `skills/mcp-schema-lint/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install mcp-schema-lint
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
