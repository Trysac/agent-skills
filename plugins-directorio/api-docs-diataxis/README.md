# api-docs-diataxis

Structure API docs into Diataxis quadrants (tutorial, how-to, reference, explanation) and check that every example matches the OpenAPI spec or code. Use when documenting an API or reorganizing existing API docs.

This plugin packages one Claude skill, `api-docs-diataxis`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Structure API docs into Diataxis quadrants (tutorial, how-to, reference, explanation) and check that every example matches the OpenAPI spec or code.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/api-docs-diataxis/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Document this API." or "Reorganize my docs with Diataxis."
- "Are my request examples still valid?"
- "A getting-started tutorial is missing."

You can also invoke it directly as `/api-docs-diataxis:api-docs-diataxis`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install api-docs-diataxis
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
