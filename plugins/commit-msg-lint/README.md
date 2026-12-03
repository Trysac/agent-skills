# commit-msg-lint

Check and fix commit messages against Conventional Commits 1.0.0 with ten rules (C001-C010) and safe auto-fix suggestions. Use when the user asks to write, review or validate a commit message, or to set up commit message rules.

This plugin packages one Claude Code skill, `commit-msg-lint`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Checks a commit message against Conventional Commits 1.0.0 with ten rules (C001-C010).
- Suggests a corrected message when a safe fix exists.
- Accepts a message as text, from a file or from standard input.
- Explains how to wire your own commit-msg hook (reference only).

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Check this commit message: feat(api): add v2 endpoint."
- "Is my commit message valid Conventional Commits?"
- "Help me set up commit message rules for my project."

You can also invoke it directly as `/commit-msg-lint:commit-msg-lint`. The step-by-step workflow Claude follows is in `skills/commit-msg-lint/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/commit-msg-lint/scripts/commit_lint.py`
- `skills/commit-msg-lint/scripts/commit_msg_lint/__init__.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.10 or newer. The package files under `scripts/` import each other, nothing else. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the commit message file or text you give it, or standard input. They do not search outside the paths you give them.

**Files written.** Writes a file only when you run it with `--fix`: it then rewrites the commit message FILE you passed, and only if the fixed message lints clean. Without `--fix` it writes nothing. It does not write anywhere else.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install commit-msg-lint@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
