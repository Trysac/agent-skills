# schema-index-design-review

Review relational schemas (DDL files) and indexes against the queries you provide: missing keys and constraints, redundant or unusable indexes and type choices. Use when reviewing DDL or choosing indexes for a set of queries.

This plugin packages one Claude skill, `schema-index-design-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review relational schemas (DDL files) and indexes against the queries you provide: missing keys and constraints, redundant or unusable indexes and type choices.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/schema-index-design-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review this schema", "design tables for...", "which indexes do I need?"
- A DDL is pasted together with queries, or a migration creates tables.

You can also invoke it directly as `/schema-index-design-review:schema-index-design-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install schema-index-design-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
