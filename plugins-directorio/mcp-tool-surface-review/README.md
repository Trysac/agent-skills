# mcp-tool-surface-review

Review and design the tool surface of an MCP server: verb_object names, descriptions that say when to use the tool, paginated listing tools, tool count, consolidation by intent and error messages an agent can recover from. Claude reads a saved tools/list JSON and applies written rules. Use when an MCP server has too many tools or agents pick the wrong one.

This plugin packages one Claude skill, `mcp-tool-surface-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Checks tool names for generic words and a leading verb, and descriptions for length and a clear when-to-use sentence.
- Flags listing tools without a limit or cursor, and servers with more than 20 tools.
- Proposes safe consolidation of CRUD tools into intent-level tools with an action enum, mapping every old tool.
- Helps write error messages that say what failed, why, and what to try next.

## How to use

Ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review the tools of my MCP server (tools.json attached)."
- "I have 40 tools and the agent picks the wrong one."
- "How should I name and describe this tool?"

You can also invoke it directly as `/mcp-tool-surface-review:mcp-tool-surface-review`. The step-by-step procedure Claude follows is in `skills/mcp-tool-surface-review/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## License

License: MIT. The full text is in the `LICENSE` file in this folder.
