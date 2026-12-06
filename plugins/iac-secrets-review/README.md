# iac-secrets-review

Find secrets in Terraform, Helm and Kustomize files and plan migration to SOPS, Vault or external-secrets. Reports locations and rule IDs only; never prints, copies or logs a secret value.

This plugin packages one Claude Code skill, `iac-secrets-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Find secrets in Terraform, Helm and Kustomize files and plan migration to SOPS, Vault or external-secrets.
- Reports locations and rule IDs only; never prints, copies or logs a secret value.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Find secrets in these Terraform and Helm files without printing them."
- "Plan a migration of these secrets to SOPS or Vault."
- "Which values files contain credentials?"

You can also invoke it directly as `/iac-secrets-review:iac-secrets-review`. The step-by-step workflow Claude follows is in `skills/iac-secrets-review/SKILL.md`.

## Scope and limits

- Secrets in application code, git history or CI variables: use a general secret scanner such as gitleaks.
- A secret in an approved agent command: use agent-config-audit, which includes a rotation plan.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/iac-secrets-review/scripts/scan.sh` - POSIX sh scanner for SK050-R01 through SK050-R08.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install iac-secrets-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
