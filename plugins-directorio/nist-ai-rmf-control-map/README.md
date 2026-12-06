# nist-ai-rmf-control-map

Map an AI project to the NIST AI RMF functions (Govern, Map, Measure, Manage) with controls and repo evidence, and list gaps. Not legal advice. Use when mapping a project to the NIST AI RMF or answering a customer's AI questionnaire.

This plugin packages one Claude skill, `nist-ai-rmf-control-map`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Map an AI project to the NIST AI RMF functions (Govern, Map, Measure, Manage) with controls and repo evidence, and list gaps. Not legal advice.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/nist-ai-rmf-control-map/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Map this project to the NIST AI RMF."
- "Which Govern controls am I missing?"
- "A US customer sent an AI questionnaire."

You can also invoke it directly as `/nist-ai-rmf-control-map:nist-ai-rmf-control-map`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install nist-ai-rmf-control-map
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
