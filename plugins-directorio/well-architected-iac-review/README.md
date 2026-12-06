# well-architected-iac-review

Review Terraform and Bicep files against reliability, security and cost pillars: single points of failure, missing backups, public exposure, unencrypted storage and oversized resources. Use when reviewing Terraform or Bicep architecture before production.

This plugin packages one Claude skill, `well-architected-iac-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review Terraform and Bicep files against reliability, security and cost pillars: single points of failure, missing backups, public exposure, unencrypted storage and oversized resources.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/well-architected-iac-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review my Terraform or Bicep architecture", "well-architected."
- Before moving a stack to production.
- Reviewing infrastructure modules.

You can also invoke it directly as `/well-architected-iac-review:well-architected-iac-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install well-architected-iac-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
