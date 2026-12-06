# mcp-security-review

Review an MCP server's design and a client's .mcp.json for tool poisoning, confused deputy, SSRF, excessive scopes, token handling and unsafe origins. Produces findings with evidence and fixes. Use when building or adding an MCP server or reviewing a .mcp.json config.

This plugin packages one Claude Code skill, `mcp-security-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Reviews an MCP client config (.mcp.json) with a scan script and a server design checklist.
- Covers tool poisoning, confused deputy, SSRF, excessive scopes, token handling and unsafe origins.
- Reports findings with evidence and a concrete fix, masking secrets.
- Never starts the server it reviews.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Is this MCP server safe to add to my config?"
- "Review my .mcp.json."
- "Check this third-party MCP server before I connect it to an agent."

You can also invoke it directly as `/mcp-security-review:mcp-security-review`. The step-by-step workflow Claude follows is in `skills/mcp-security-review/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/mcp-security-review/scripts/scan.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the config JSON file you name. They do not search outside the paths you give them.

**Files written.** It never modifies or creates files in your project. It uses a temporary file or directory created with `mktemp` for intermediate output and removes it on exit; results are printed to standard output.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install mcp-security-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
