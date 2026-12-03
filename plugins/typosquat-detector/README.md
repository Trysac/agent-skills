# typosquat-detector

Flag PyPI and npm package names that imitate popular packages (homoglyphs, separator tricks, affixes, one-edit typos) and say which rule matched. Use when the user reviews new dependencies, requirements.txt or package.json entries.

This plugin packages one Claude Code skill, `typosquat-detector`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Flags PyPI and npm package names that imitate popular packages.
- Detects homoglyphs, separator tricks, affixes and one-edit typos and says which rule matched.
- Checks the package names you pass on the command line, for example entries you copy from requirements.txt or package.json.
- Compares against a small bundled list of popular names, or your own list passed as a file; it needs no network lookup.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Are any of these dependencies typosquats?"
- "Review the new entries in my requirements.txt."
- "Check this package name against popular packages."

You can also invoke it directly as `/typosquat-detector:typosquat-detector`. The step-by-step workflow Claude follows is in `skills/typosquat-detector/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/typosquat-detector/scripts/typosquat_detector.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.10 or newer. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the optional popular-names file you pass with --popular; package names are given as command-line arguments. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install typosquat-detector@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
