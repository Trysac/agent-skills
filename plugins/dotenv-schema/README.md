# dotenv-schema

Validate .env files against a JSON schema (string, int, bool, enum, url, duration, pattern) and generate a .env.example. Use when checking a .env file, documenting required variables or catching config drift. Prints key names only, never values.

This plugin packages one Claude Code skill, `dotenv-schema`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Validates .env files against a JSON schema (string, int, bool, enum, url, duration, pattern).
- Generates a .env.example from the same schema.
- Reports key names, line numbers and issue codes only; it never prints values.
- Never reads the process environment.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Validate my .env file against a schema."
- "Generate a .env.example from my schema."
- "Is any required variable missing from my .env?"

You can also invoke it directly as `/dotenv-schema:dotenv-schema`. The step-by-step workflow Claude follows is in `skills/dotenv-schema/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/dotenv-schema/scripts/dotenv_schema.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the .env and schema files you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module (the only URL-related import is `urllib.parse`, used to split strings, never to fetch).

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install dotenv-schema@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
