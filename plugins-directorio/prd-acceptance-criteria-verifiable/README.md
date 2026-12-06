# prd-acceptance-criteria-verifiable

Convert a PRD into user stories with Given/When/Then acceptance criteria, flagging vague terms and untestable requirements; each criterion is checked for an observable outcome. Use when turning a PRD into user stories or checking that requirements are testable.

This plugin packages one Claude skill, `prd-acceptance-criteria-verifiable`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Convert a PRD into user stories with Given/When/Then acceptance criteria, flagging vague terms and untestable requirements; each criterion is checked for an observable outcome.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/prd-acceptance-criteria-verifiable/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Turn this PRD into user stories."
- "Write acceptance criteria" or "are these requirements testable?"
- "Find ambiguity in this specification."

You can also invoke it directly as `/prd-acceptance-criteria-verifiable:prd-acceptance-criteria-verifiable`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install prd-acceptance-criteria-verifiable
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
