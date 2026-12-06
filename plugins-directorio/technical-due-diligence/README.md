# technical-due-diligence

Run a technical due diligence on a local repo: debt hotspots, dependency and test health, bus factor from git history, and a continuity cost range with stated assumptions and shown arithmetic. Use when inheriting or acquiring a codebase and its technical risk must be assessed.

This plugin packages one Claude skill, `technical-due-diligence`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Run a technical due diligence on a local repo: debt hotspots, dependency and test health, bus factor from git history, and a continuity cost range with stated assumptions and shown arithmetic.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/technical-due-diligence/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Do a technical due diligence of this repo."
- "We inherited this code; what is the risk?"
- "What is the bus factor?"

You can also invoke it directly as `/technical-due-diligence:technical-due-diligence`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install technical-due-diligence
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
