# saas-pricing-unit-economics

Compute gross margin, CAC, LTV and plan structure for a technical product from real infrastructure and LLM costs in a costs file, with shown decimal arithmetic and listed assumptions. Use when pricing a technical product or checking its margin, CAC and LTV.

This plugin packages one Claude skill, `saas-pricing-unit-economics`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Compute gross margin, CAC, LTV and plan structure for a technical product from real infrastructure and LLM costs in a costs file, with shown decimal arithmetic and listed assumptions.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/saas-pricing-unit-economics/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "At what price do I sell this?"
- "Compute the margin with my LLM costs."
- "LTV and CAC of my product."

You can also invoke it directly as `/saas-pricing-unit-economics:saas-pricing-unit-economics`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install saas-pricing-unit-economics
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
