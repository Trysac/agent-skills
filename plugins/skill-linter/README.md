# skill-linter

Lint agent skill folders (SKILL.md) for frontmatter, name, description limits, trigger cues, body length and broken links. Use when the user asks to validate, review or fix a SKILL.md before committing or publishing.

This plugin packages one Claude Code skill, `skill-linter`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Lints agent skill folders for frontmatter, name, description limits, trigger cues and body length.
- Checks for broken links inside the skill.
- Reports findings you can fix before committing or publishing.
- Never modifies the skill.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Lint my SKILL.md."
- "Validate this skill folder before I publish it."
- "Why does my skill description fail the check?"

You can also invoke it directly as `/skill-linter:skill-linter`. The step-by-step workflow Claude follows is in `skills/skill-linter/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/skill-linter/scripts/skill_lint.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the skill folders you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install skill-linter@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
