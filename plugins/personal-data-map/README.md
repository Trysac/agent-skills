# personal-data-map

Map personal data in SQL schemas: parse CREATE TABLE, classify columns by name, flag special categories and tables linked to people by foreign keys. Use when the user asks for a personal data inventory or privacy review of a schema.

This plugin packages one Claude Code skill, `personal-data-map`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Maps personal data in SQL schemas by parsing CREATE TABLE statements.
- Classifies columns by name and flags special-category data.
- Flags tables linked to people through foreign keys.
- Outputs Markdown or JSON and can exit non-zero for chosen categories.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Which tables in schema.sql hold personal data?"
- "Build a personal data inventory from my schema."
- "Does my schema store special-category data?"

You can also invoke it directly as `/personal-data-map:personal-data-map`. The step-by-step workflow Claude follows is in `skills/personal-data-map/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/personal-data-map/scripts/personal_data_map.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.10 or newer. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the SQL schema file you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install personal-data-map@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
