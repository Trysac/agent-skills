# agent-ci-hardening

Harden CI workflows used by coding agents: GITHUB_TOKEN permissions, action pinning by SHA, pull_request_target risks, untrusted inputs in run steps. Covers GitHub Actions, GitLab CI and Azure Pipelines. Use when an agent edits or runs CI workflows, or before enabling agent-driven pull requests.

This plugin packages one Claude Code skill, `agent-ci-hardening`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Scans GitHub Actions workflow files with a small awk script and reports findings as `RULE file:line message`.
- Explains GITHUB_TOKEN permissions, pinning actions by SHA, pull_request_target risks and untrusted inputs in run steps.
- Provides a hardened workflow template and a reference of the rules and their fix patterns.
- Works on files only: it never runs a pipeline and never looks up what a tag points to.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review this workflow before the agent edits it."
- "Why is pull_request_target dangerous here?"
- "Pin all actions and cut the token permissions."

You can also invoke it directly as `/agent-ci-hardening:agent-ci-hardening`. The step-by-step workflow Claude follows is in `skills/agent-ci-hardening/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/agent-ci-hardening/scripts/scan-workflows.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the workflow file or repository directory you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install agent-ci-hardening@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
