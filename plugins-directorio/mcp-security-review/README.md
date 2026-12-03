# mcp-security-review

Review an MCP client config (.mcp.json) and server design before you trust it: instructions aimed at the model, remote servers over plain http or ws, static secrets in config, unpinned npx/bunx/uvx packages, plus a design checklist. Claude reads the config; it never starts a server. Use before adding an MCP server to a config.

This plugin packages one Claude skill, `mcp-security-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Flags hidden instructions aimed at the model in descriptions (R01).
- Flags remote servers over plain http or ws (R02), static secrets in config (R03, always masked) and unpinned npx, bunx or uvx packages (R04).
- Walks a design checklist for SSRF, broad scopes, confused deputy and tool name shadowing (R05 to R08).
- Reports evidence and a concrete fix for each finding.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Is this MCP server safe to add to my config?"
- "Review my .mcp.json."
- "I want to wire a third-party MCP server into my agent; what should I check first?"

You can also invoke it directly as `/mcp-security-review:mcp-security-review`. The step-by-step procedure Claude follows is in `skills/mcp-security-review/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install mcp-security-review
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
