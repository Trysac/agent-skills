# openapi-diff

Compare two OpenAPI 3.0/3.1 JSON specs and classify each change as breaking, warning or info with ten rules. Use when reviewing an API contract change, checking for breaking changes before a release, or gating CI on API compatibility.

This plugin packages one Claude Code skill, `openapi-diff`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Compares two OpenAPI 3.0/3.1 JSON specs.
- Labels every difference as breaking, warning or info using ten fixed rules.
- Supports use as a CI gate on API compatibility.
- Reads JSON only; YAML specs must be converted first.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Does this OpenAPI change break clients?"
- "List the breaking changes between these two specs."
- "Gate my CI on API compatibility."

You can also invoke it directly as `/openapi-diff:openapi-diff`. The step-by-step workflow Claude follows is in `skills/openapi-diff/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/openapi-diff/scripts/openapi_diff.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the two spec files you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install openapi-diff@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
