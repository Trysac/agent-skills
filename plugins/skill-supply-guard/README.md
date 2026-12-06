# skill-supply-guard

Audit a third-party SKILL.md folder before installing: prompt injection, exfiltration, env reads, network plus local files, obfuscation, dangerous scripts. Returns install/review/reject verdict with line evidence. Use when installing a third-party skill or reviewing a downloaded skill folder.

This plugin packages one Claude Code skill, `skill-supply-guard`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Audits a third-party SKILL.md folder before you install it.
- Looks for prompt injection, exfiltration, environment reads, network plus local files, obfuscation and dangerous scripts.
- Returns an install, review or reject verdict with line evidence.
- Reads the folder as text and never runs its scripts.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Is this skill safe to install?"
- "Audit this downloaded skill folder."
- "Check this skill for exfiltration or obfuscated code."

You can also invoke it directly as `/skill-supply-guard:skill-supply-guard`. The step-by-step workflow Claude follows is in `skills/skill-supply-guard/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/skill-supply-guard/scripts/scan.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only every file in the skill folder you name. They do not search outside the paths you give them.

**Files written.** It never modifies or creates files in your project. It uses a temporary file or directory created with `mktemp` for intermediate output and removes it on exit; results are printed to standard output.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install skill-supply-guard@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
