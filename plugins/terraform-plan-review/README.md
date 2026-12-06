# terraform-plan-review

Review a terraform show -json plan: flag deletes and replacements, estimate rough monthly cost delta by resource type, surface drift, and give a go/no-go summary. File-only, no cloud access. Use when a Terraform plan is ready for review before apply.

This plugin packages one Claude Code skill, `terraform-plan-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Reviews a terraform show -json plan file.
- Flags deletes and replacements and surfaces drift.
- Estimates a rough monthly cost delta by resource type.
- Gives a go/no-go summary; file-only, with no cloud access.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review this Terraform plan."
- "Will this plan delete or replace anything?"
- "Give me a go/no-go on this plan."

You can also invoke it directly as `/terraform-plan-review:terraform-plan-review`. The step-by-step workflow Claude follows is in `skills/terraform-plan-review/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/terraform-plan-review/scripts/summarize.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the plan JSON file you name. They do not search outside the paths you give them.

**Files written.** It never modifies or creates files in your project. It uses a temporary file or directory created with `mktemp` for intermediate output and removes it on exit; results are printed to standard output.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install terraform-plan-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
