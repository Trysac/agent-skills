# cloud-finops-iac-pack

Orchestrates an integral cloud cost and infrastructure review: savings plan, IaC cost impact, backup and DR runbook, Well-Architected IaC review and Helm chart review. Use when cloud spend and infrastructure-as-code need to be reviewed together.

This plugin packages one Claude skill, `cloud-finops-iac-pack`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Orchestrates an integral cloud cost and infrastructure review: savings plan, IaC cost impact, backup and DR runbook, Well-Architected IaC review and Helm chart review.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/cloud-finops-iac-pack/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review our cloud cost, Terraform or Bicep, Helm charts and recovery together."
- "Give me an integral review of savings, IaC change impact, backups, architecture and charts."

You can also invoke it directly as `/cloud-finops-iac-pack:cloud-finops-iac-pack`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install cloud-finops-iac-pack
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
