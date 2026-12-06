# agent-threat-model

Build a threat model for an AI agent: assets, tools, trust boundaries, permissions, blast radius, STRIDE adapted to agents. Produces a Markdown report with ranked threats and mitigations. Use when designing a new agent, granting it tools, or preparing a security review.

This plugin packages one Claude Code skill, `agent-threat-model`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Creates a starter agent model file and lists its tools in a table.
- Provides a blast-radius scoring table and a STRIDE reading adapted to agents.
- Produces a Markdown threat report with ranked threats and mitigations from a template.
- Works from what you describe; it never runs the agent or touches your systems.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Threat model my coding agent."
- "What is the blast radius of this agent's tools?"
- "Which tool should require human approval first?"

You can also invoke it directly as `/agent-threat-model:agent-threat-model`. The step-by-step workflow Claude follows is in `skills/agent-threat-model/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/agent-threat-model/scripts/new-model.sh`
- `skills/agent-threat-model/scripts/tool-table.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the model file you name. They do not search outside the paths you give them.

**Files written.** `new-model.sh` creates the new model file whose path you pass (it refuses to overwrite an existing file). `tool-table.sh` writes nothing. It does not write anywhere else.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install agent-threat-model@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
