# dotenv-schema

Validate .env files against a JSON schema (string, int, bool, enum, url, duration, pattern) and draft a .env.example. Claude checks key names first and reports key names only, never values. Use when checking a .env file, documenting required variables or catching config drift.

This plugin packages one Claude skill, `dotenv-schema`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Checks that required variables are present, that no unknown or duplicate keys exist, and (when values may be read) that types, ranges and patterns match the schema.
- Reports key names, line numbers and issue codes only, never values.
- Drafts a JSON schema from the code that reads configuration, marking credentials as secret.
- Drafts a .env.example with secrets and defaults handled safely.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Validate my .env against schema.json, key names only."
- "Write a schema for the variables my app reads and generate a .env.example."
- "Which required variables are missing from .env.production?"

You can also invoke it directly as `/dotenv-schema:dotenv-schema`. The step-by-step procedure Claude follows is in `skills/dotenv-schema/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install dotenv-schema
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
