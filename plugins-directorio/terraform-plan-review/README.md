# terraform-plan-review

Review a terraform show -json plan: flag deletes and replacements, severity for stateful resource types, surface drift, give a rough monthly cost reading and a go/no-go verdict. Claude reads the JSON file only; no cloud access and no Terraform runs. Use before anyone runs terraform apply.

This plugin packages one Claude skill, `terraform-plan-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Lists every delete and replacement in a plan and rates stateful resource types such as databases, buckets, disks and key stores as high severity.
- Explains why each replacement happens and which attributes force it, names only.
- Surfaces drift between the real world and the state.
- Gives a rough, assumption-labelled cost reading and an apply, apply with changes or stop verdict.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review this plan.json before I apply."
- "What gets destroyed or replaced in this Terraform plan?"
- "Is there drift in this plan, and what should I guard with prevent_destroy?"

You can also invoke it directly as `/terraform-plan-review:terraform-plan-review`. The step-by-step procedure Claude follows is in `skills/terraform-plan-review/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install terraform-plan-review
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
