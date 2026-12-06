# ef-core-migrations-review

Review EF Core migrations and LINQ queries in source files: destructive operations, N+1 patterns, client-side evaluation, missing indexes and AsNoTracking. Use when adding an EF Core migration or when a LINQ query is slow.

This plugin packages one Claude skill, `ef-core-migrations-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review EF Core migrations and LINQ queries in source files: destructive operations, N+1 patterns, client-side evaluation, missing indexes and AsNoTracking.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/ef-core-migrations-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "I added or generated a migration (files under Migrations/)."
- "A query is slow or the logs show N+1."
- "Review this DbContext or repository."

You can also invoke it directly as `/ef-core-migrations-review:ef-core-migrations-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install ef-core-migrations-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
