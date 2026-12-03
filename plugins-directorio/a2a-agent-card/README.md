# a2a-agent-card

Review and draft A2A protocol Agent Cards (v1.0.0 field rules) with JSON-path findings, media type and URL checks, and the well-known discovery URL. Claude checks the card by reading it. Use when the user writes, reviews or debugs an agent-card.json.

This plugin packages one Claude skill, `a2a-agent-card`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Reviews an A2A Agent Card against the v1.0.0 field rules and reports one finding per issue with its JSON path and severity.
- Drafts an Agent Card from a short description of your agent.
- Checks media types and URLs in the card.
- Works out the well-known discovery URL for an agent base URL (computed only, never fetched).

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Validate my agent-card.json against the A2A spec."
- "Generate an A2A Agent Card for my agent from this description."
- "Where do I have to publish my agent card so other agents can discover it?"

You can also invoke it directly as `/a2a-agent-card:a2a-agent-card`. The step-by-step procedure Claude follows is in `skills/a2a-agent-card/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install a2a-agent-card
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
