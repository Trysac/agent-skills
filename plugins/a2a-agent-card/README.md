# a2a-agent-card

Validate and build A2A protocol Agent Cards (v1.0.0 field rules) with JSON-path issues, media type and URL checks, and the well-known discovery URL. Use when the user writes, reviews or debugs an agent-card.json.

This plugin packages one Claude Code skill, `a2a-agent-card`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Validates an A2A Agent Card against the v1.0.0 field rules and prints one line per issue with its JSON path.
- Builds an Agent Card from a small JSON spec of your agent.
- Checks media types and URLs in the card.
- Computes the well-known discovery URL for an agent base URL (computed only, never fetched).

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Validate my agent-card.json against the A2A spec."
- "Generate an A2A Agent Card for my agent from this description."
- "Where do I have to publish my agent card so other agents can discover it?"

You can also invoke it directly as `/a2a-agent-card:a2a-agent-card`. The step-by-step workflow Claude follows is in `skills/a2a-agent-card/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/a2a-agent-card/scripts/a2a_agent_card.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.10 or newer. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the card or spec JSON file you name. They do not search outside the paths you give them.

**Files written.** Writes a file only when you pass `build SPEC.json --output CARD.json`: the generated card is written to the path you give. Otherwise it prints to standard output. It does not write anywhere else.

**Network.** No network access: the scripts contain no network calls and import no networking module (the only URL-related import is `urllib.parse`, used to split strings, never to fetch).

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install a2a-agent-card@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
