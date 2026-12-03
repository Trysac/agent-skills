# pr-size-guard

Measure pull request size from git numstat or a diff, skipping lock and generated files, and plan how to split big changes into reviewable slices. Use when the user asks if a PR is too big, wants a size check, or asks to split a PR.

This plugin packages one Claude Code skill, `pr-size-guard`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Measures pull request size from git numstat output or a unified diff.
- Skips lock and generated files and classifies the change as ok, warn or fail.
- Proposes directory-based slices that each fit a line limit.
- Does not run git: you pipe the diff or numstat in.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Is this PR too big?"
- "Split this branch into reviewable slices."
- "Check the size of my change before I open a PR."

You can also invoke it directly as `/pr-size-guard:pr-size-guard`. The step-by-step workflow Claude follows is in `skills/pr-size-guard/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/pr-size-guard/scripts/pr_size.py`
- `skills/pr-size-guard/scripts/pr_size_guard/__init__.py`
- `skills/pr-size-guard/scripts/pr_size_guard/__main__.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.10 or newer. The package files under `scripts/` import each other, nothing else. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the numstat or diff file you name, or standard input. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install pr-size-guard@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
