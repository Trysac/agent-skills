# agent-manifest-lint

Review an AI agent manifest (JSON) for least privilege. Flags wildcard or root permissions, undeclared or unused tool grants, sensitive write paths and inline secrets with nine written rules (AM001 to AM009). Claude checks the manifest by reading it.

This plugin packages one Claude skill, `agent-manifest-lint`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Checks required fields, name, version and description limits (AM001).
- Flags wildcard and root permissions (AM002) and sensitive write paths such as /etc, .. segments and .ssh (AM008).
- Flags tool grants that are not declared at manifest level (AM003), unused grants (AM004), duplicate tool names (AM005) and pasted secret values in env (AM006).
- Proposes the narrowest fix for each finding; edits the file only when you ask.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review this agent manifest for over-broad permissions."
- "Harden the tool permissions in manifest.json."
- "Why is fs:write:/ flagged, and what should I use instead?"

You can also invoke it directly as `/agent-manifest-lint:agent-manifest-lint`. The step-by-step procedure Claude follows is in `skills/agent-manifest-lint/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install agent-manifest-lint
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
