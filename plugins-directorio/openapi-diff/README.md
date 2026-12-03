# openapi-diff

Compare two OpenAPI 3.0/3.1 specs (base and head) and classify each change as breaking, warning or info with ten written rules. Claude reads both files and applies the rules. Use when reviewing an API contract change or checking for breaking changes before a release.

This plugin packages one Claude skill, `openapi-diff`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Compares a base and a head OpenAPI spec and labels every change as breaking, warning or info using ten fixed rules.
- Detects removed operations, new required parameters or request properties, removed request enum values and removed response properties.
- Flags type changes, response enums that gained values and changed schema compositions for human review.
- Explains each breaking change from the client's point of view and suggests a non-breaking alternative.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Compare openapi.base.json with openapi.json: does this break clients?"
- "List the breaking changes in this API pull request."
- "Before the release, which operations or parameters changed incompatibly?"

You can also invoke it directly as `/openapi-diff:openapi-diff`. The step-by-step procedure Claude follows is in `skills/openapi-diff/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install openapi-diff
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
