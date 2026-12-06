# agent-config-audit

Audit .claude/settings*.json, Codex and Cursor agent configs for broad allow rules, missing deny rules and secrets in approved commands; propose a minimal patch. Use when sharing a repo, after a leak, or when reviewing agent permission settings.

This plugin packages one Claude Code skill, `agent-config-audit`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Audits Claude Code settings files for broad allow rules, missing deny rules and secrets in approved commands.
- Prints one finding per line with id, severity, line and masked evidence (first 4 characters plus ****).
- Proposes the smallest patch as a diff and asks you to confirm each change; it does not apply patches on its own.
- Includes a secret rotation plan for the case where a token was exposed.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review my settings.json for Claude Code, are my permissions too broad?"
- "I pasted a token into an approved command, what now?"
- "Harden the permissions of this repo before I share it."

You can also invoke it directly as `/agent-config-audit:agent-config-audit`. The step-by-step workflow Claude follows is in `skills/agent-config-audit/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/agent-config-audit/scripts/audit.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the settings file you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install agent-config-audit@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
