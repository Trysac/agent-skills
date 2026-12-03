# mcp-tool-design

Review and design MCP tools for agents: granularity, names, input schemas, agent-friendly errors, pagination, and consolidating servers with too many tools. Use when designing or auditing an MCP server's tool surface.

This plugin packages one Claude Code skill, `mcp-tool-design`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Reviews MCP tool definitions for granularity, names, descriptions, pagination limits and tool count.
- Helps consolidate servers with too many tools into intent-level tools without dropping capabilities.
- Guides agent-friendly error messages that say what failed, why and what to try next.
- Includes a review script for a saved tools JSON file.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review the tools of my MCP server."
- "I have 40 tools and the agent picks the wrong one."
- "Write error messages an agent can recover from."

You can also invoke it directly as `/mcp-tool-design:mcp-tool-design`. The step-by-step workflow Claude follows is in `skills/mcp-tool-design/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/mcp-tool-design/scripts/review.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the tools JSON file you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install mcp-tool-design@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
