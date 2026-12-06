# eu-ai-act-classification-dossier

Classify an AI system under the EU AI Act (role, Annex III area, transparency duties) and build an evidence dossier of obligations and gaps. Not legal advice. Use when asking whether an AI system is high-risk under the EU AI Act or preparing its evidence.

This plugin packages one Claude skill, `eu-ai-act-classification-dossier`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Classify an AI system under the EU AI Act (role, Annex III area, transparency duties) and build an evidence dossier of obligations and gaps. Not legal advice.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/eu-ai-act-classification-dossier/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Is my system high-risk under the EU AI Act?"
- "Are we provider or deployer?"
- "Prepare the evidence dossier for Annex III."

You can also invoke it directly as `/eu-ai-act-classification-dossier:eu-ai-act-classification-dossier`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install eu-ai-act-classification-dossier
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
