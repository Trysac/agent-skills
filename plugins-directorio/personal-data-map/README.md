# personal-data-map

Map personal data in SQL schemas: read CREATE TABLE statements, classify columns by name, flag special categories and tables linked to people by foreign keys. Claude reads the schema file; it never connects to a database.

This plugin packages one Claude skill, `personal-data-map`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Classifies columns by name into categories such as direct identifier, name, date of birth, contact address, online identifier, financial, location and special category.
- Assigns each table a role: subject, linked (through foreign keys) or none.
- Lists special-category tables separately.
- Walks a review checklist to catch missed or coincidental matches before the map is final.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Map the personal data in schema.sql."
- "Which tables in this schema store special-category data?"
- "Prepare a data inventory from our migrations."

You can also invoke it directly as `/personal-data-map:personal-data-map`. The step-by-step procedure Claude follows is in `skills/personal-data-map/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install personal-data-map
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
