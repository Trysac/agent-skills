# skill-context-budget

Measure per-turn token cost of installed skills, CLAUDE.md/AGENTS.md and MCP tool definitions, then rank what to trim. Use when context fills fast, before installing many skills, or when auditing context overhead.

This plugin packages one Claude Code skill, `skill-context-budget`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Measures the per-turn token cost of skills, CLAUDE.md/AGENTS.md and MCP tool definitions.
- Ranks what to trim first.
- Includes a trim playbook for reducing context overhead.
- Scans only the paths you give it.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "My context fills fast, what is costing the most?"
- "Audit my context overhead before I install more skills."
- "Rank which skills I should trim."

You can also invoke it directly as `/skill-context-budget:skill-context-budget`. The step-by-step workflow Claude follows is in `skills/skill-context-budget/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/skill-context-budget/scripts/scan.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the paths you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install skill-context-budget@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
