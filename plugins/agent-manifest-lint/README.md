# agent-manifest-lint

Lint an AI agent manifest (JSON) for least privilege. Flags wildcard or root permissions, undeclared or unused tool grants, sensitive write paths and inline secrets. Use when the user asks to review, harden or fix agent or tool permissions.

This plugin packages one Claude Code skill, `agent-manifest-lint`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Lints a JSON agent manifest for least privilege.
- Flags wildcard or root permissions, undeclared or unused tool grants, sensitive write paths and inline secrets.
- Reports each finding with a rule id, severity and an RFC 6901 JSON Pointer.
- Guides narrowing each grant and re-linting until there are no errors.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review the permissions in my agent manifest."
- "Harden this agent manifest to least privilege."
- "Why does this manifest fail the lint?"

You can also invoke it directly as `/agent-manifest-lint:agent-manifest-lint`. The step-by-step workflow Claude follows is in `skills/agent-manifest-lint/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/agent-manifest-lint/scripts/lint_manifest.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.10 or newer. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the manifest JSON file you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install agent-manifest-lint@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
