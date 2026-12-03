# eu-ai-act-checklist

Build an EU AI Act (2024/1689 as amended by 2026/1744) obligations checklist for an AI system from a short interview, with the date each obligation applies from. Claude applies a written decision table. Not legal advice.

This plugin packages one Claude skill, `eu-ai-act-checklist`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Interviews you about the system: role, prohibited practices, Annex I and Annex III, Art. 6(3) exception, transparency and general-purpose AI.
- Applies a written decision table to classify the system as prohibited, high risk, limited or minimal.
- Produces a Markdown checklist of obligations with the date each applies from, plus notes on transitional rules.
- Always carries a not-legal-advice notice and the date the table was verified.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Which EU AI Act obligations apply to my recruiting assistant?"
- "Is my chatbot high-risk under Annex III, and when do the Article 50 duties start?"
- "Build an AI Act checklist for a general-purpose model I provide."

You can also invoke it directly as `/eu-ai-act-checklist:eu-ai-act-checklist`. The step-by-step procedure Claude follows is in `skills/eu-ai-act-checklist/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install eu-ai-act-checklist
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
