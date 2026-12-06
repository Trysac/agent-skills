# well-architected-iac-review

Review Terraform and Bicep files against reliability, security and cost pillars: single points of failure, missing backups, public exposure, unencrypted storage, oversized resources. Offline. Use when reviewing Terraform or Bicep architecture before production.

This plugin packages one Claude Code skill, `well-architected-iac-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review Terraform and Bicep files against reliability, security and cost pillars: single points of failure, missing backups, public exposure, unencrypted storage, oversized resources.
- Offline.
- Best used when reviewing Terraform or Bicep architecture before production.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review this Terraform against reliability, security and cost pillars."
- "Is any storage unencrypted or publicly open?"
- "Which resources lack cost tags?"

You can also invoke it directly as `/well-architected-iac-review:well-architected-iac-review`. The step-by-step workflow Claude follows is in `skills/well-architected-iac-review/SKILL.md`.

## Scope and limits

- A specific plan with deletes and replacements: use terraform-plan-review.
- Secrets in the IaC: use iac-secrets-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/well-architected-iac-review/scripts/iac-lite.awk` - iac-lite.awk: heuristic SK082-R03 (unencrypted storage),...
- `skills/well-architected-iac-review/scripts/scan.sh` - Lite review of Terraform and Bicep files: SK082-R03, R04...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install well-architected-iac-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
