# iac-cost-impact-review

Estimate the monthly cost impact of a Terraform plan JSON using a price table you provide: added, changed and removed resources and costly items, with shown arithmetic. Use when a Terraform plan changes resources and its monthly cost impact is needed.

This plugin packages one Claude skill, `iac-cost-impact-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Estimate the monthly cost impact of a Terraform plan JSON using a price table you provide: added, changed and removed resources and costly items, with shown arithmetic.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/iac-cost-impact-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "A terraform show -json plan is attached: how much will this cost?"
- "Instance or disk sizes change in this infrastructure pull request."

You can also invoke it directly as `/iac-cost-impact-review:iac-cost-impact-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install iac-cost-impact-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
