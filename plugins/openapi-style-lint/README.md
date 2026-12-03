# openapi-style-lint

Lint an OpenAPI 3.0/3.1 JSON document against ten style rules (operationId, kebab-case paths, tags, summaries, response descriptions) and apply safe idempotent autofixes. Use when reviewing or cleaning an API spec or enforcing naming conventions.

This plugin packages one Claude Code skill, `openapi-style-lint`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Lints an OpenAPI 3.0/3.1 JSON document against ten style rules (OAS001-OAS010).
- Checks operationId, kebab-case paths, tags, summaries and response descriptions.
- Applies four safe, idempotent autofixes and prints the result without modifying the original file.
- Reads JSON only; YAML specs must be converted first.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Lint my OpenAPI spec for style."
- "Make my operationIds camelCase and paths kebab-case."
- "Clean up this generated OpenAPI file."

You can also invoke it directly as `/openapi-style-lint:openapi-style-lint`. The step-by-step workflow Claude follows is in `skills/openapi-style-lint/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/openapi-style-lint/scripts/openapi_style_lint.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the spec file you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install openapi-style-lint@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
