# eu-ai-act-checklist

Build an EU AI Act (2024/1689 as amended by 2026/1744) obligations checklist for an AI system. Use when asked about AI Act compliance, high-risk, Annex III, Article 50 transparency, GPAI or application dates. Not legal advice.

This plugin packages one Claude Code skill, `eu-ai-act-checklist`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Turns answers about an AI system into a list of EU AI Act obligations with the date each applies from.
- Based on Regulation (EU) 2024/1689 as amended by Regulation (EU) 2026/1744, with a verification date.
- Asks a fixed list of questions and runs a script on a JSON answers file.
- Always includes a not-legal-advice notice.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Which EU AI Act obligations apply to my system?"
- "Is my hiring tool high-risk under Annex III?"
- "What are the Article 50 transparency duties and when do they apply?"

You can also invoke it directly as `/eu-ai-act-checklist:eu-ai-act-checklist`. The step-by-step workflow Claude follows is in `skills/eu-ai-act-checklist/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/eu-ai-act-checklist/scripts/assess.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the JSON answers file you name or standard input. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install eu-ai-act-checklist@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
