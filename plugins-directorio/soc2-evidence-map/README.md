# soc2-evidence-map

Map SOC 2 trust criteria to evidence found in a repo, IaC and CI config, and list gaps with suggested owners. Not legal or audit advice. Use when preparing for a SOC 2 audit or checking which evidence a repo already holds.

This plugin packages one Claude skill, `soc2-evidence-map`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Map SOC 2 trust criteria to evidence found in a repo, IaC and CI config, and list gaps with suggested owners. Not legal or audit advice.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/soc2-evidence-map/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Prepare me for SOC 2." / "Which evidence do I hold in the repo for CC6?" / "Which gaps before the audit?"
- A repo with CI workflow folders, `terraform/` or `SECURITY.md`.

You can also invoke it directly as `/soc2-evidence-map:soc2-evidence-map`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install soc2-evidence-map
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
