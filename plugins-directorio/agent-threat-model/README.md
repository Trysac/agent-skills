# agent-threat-model

Build a threat model for an AI agent from a short description of what it can touch: blast radius per tool, STRIDE reading adapted to agents, seven starter checks, ranked threats with mitigations, as a Markdown report. Claude scores by hand from written tables. Use for agent design reviews and security sections.

This plugin packages one Claude skill, `agent-threat-model`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Collects a structured description of the agent: data, inputs, tools, approval and credentials.
- Scores each tool's blast radius with a simple additive table.
- Walks STRIDE per tool and trust boundary and applies seven starter checks (SK004-R01 to R07).
- Ranks threats by likelihood times impact and writes a Markdown report with mitigations and residual controls.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Threat model my coding agent."
- "Which of my agent's tools should require human approval first?"
- "Write the security section for our agent design doc."

You can also invoke it directly as `/agent-threat-model:agent-threat-model`. The step-by-step procedure Claude follows is in `skills/agent-threat-model/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install agent-threat-model
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
