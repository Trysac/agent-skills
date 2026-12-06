# gitlab-azure-pipelines-optimizer

Optimize GitLab CI and Azure Pipelines YAML: add caching, parallel jobs, rules/path filters, interruptible runs and shallow clones. Static review of pipeline files, offline. Use when a GitLab CI or Azure Pipelines run is slow or uses too many CI minutes.

This plugin packages one Claude Code skill, `gitlab-azure-pipelines-optimizer`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Optimize GitLab CI and Azure Pipelines YAML: add caching, parallel jobs, rules/path filters, interruptible runs and shallow clones.
- Static review of pipeline files, offline.
- Best used when a GitLab CI or Azure Pipelines run is slow or uses too many CI minutes.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Speed up this GitLab CI pipeline."
- "Add caching and path filters to my Azure Pipeline."
- "Why does this pipeline use so many CI minutes?"

You can also invoke it directly as `/gitlab-azure-pipelines-optimizer:gitlab-azure-pipelines-optimizer`. The step-by-step workflow Claude follows is in `skills/gitlab-azure-pipelines-optimizer/SKILL.md`.

## Scope and limits

- GitHub Actions workflows: this optimizer reads GitLab CI and Azure Pipelines YAML; for workflow security use agent-ci-hardening.
- Security of the pipeline (tokens, untrusted input): use agent-ci-hardening.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/gitlab-azure-pipelines-optimizer/scripts/r01.awk` - SK084-R01: dependencies installed without a cache.
- `skills/gitlab-azure-pipelines-optimizer/scripts/r03.awk` - SK084-R03: no rules or path filters.
- `skills/gitlab-azure-pipelines-optimizer/scripts/scan.sh` - Lite scan: SK084-R01 and SK084-R03 for GitLab CI and Azure...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install gitlab-azure-pipelines-optimizer@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
