# repo-health

Score a local repository on docs, tests, CI, security and maintenance with ten weighted offline checks and an A-F grade. Use when the user asks how healthy, complete or well maintained a repository is, or what basics it lacks.

This plugin packages one Claude Code skill, `repo-health`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Scores a local repository on docs, tests, CI, security and maintenance.
- Runs ten weighted offline checks and gives a 0-100 score with an A-F grade.
- Reads files without following symlinks and never runs repository code.
- Takes two git facts (tracked files and last commit date) as input files you produce yourself.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "How healthy is this repository?"
- "What basics is my project missing before I open-source it?"
- "Give my repo a health grade."

You can also invoke it directly as `/repo-health:repo-health`. The step-by-step workflow Claude follows is in `skills/repo-health/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/repo-health/scripts/repo_health.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.10 or newer. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the repository directory you name and the optional git-facts files you pass, or standard input. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install repo-health@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
