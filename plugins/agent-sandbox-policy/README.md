# agent-sandbox-policy

Design and validate a sandbox policy for an autonomous agent: allowed paths, commands and network by risk tier, with templates and a validator. Decides isolation level; does not build containers. Use when letting an agent run unattended or choosing its isolation level.

This plugin packages one Claude Code skill, `agent-sandbox-policy`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Classifies an agent task into a risk tier using a questionnaire (the lite edition covers tiers 1 and 2).
- Provides policy.yaml templates for allowed paths, commands and network.
- Validates a policy.yaml with an offline awk validator and keeps credential paths denied.
- Decides isolation level only; it does not build containers.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "What sandbox do I need for this agent?"
- "Design the policy for paths, commands and network."
- "Validate my policy.yaml."

You can also invoke it directly as `/agent-sandbox-policy:agent-sandbox-policy`. The step-by-step workflow Claude follows is in `skills/agent-sandbox-policy/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/agent-sandbox-policy/scripts/validate-lite.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the policy.yaml file you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install agent-sandbox-policy@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
