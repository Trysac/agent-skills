# agent-config-audit

Audit Claude Code settings files (.claude/settings*.json) for broad allow rules, arbitrary interpreters, network tools without a domain, missing deny rules and secrets in approved commands, then propose a minimal patch. Claude applies five written rules by reading the file. Use before sharing a repo or after a leaked token.

This plugin packages one Claude skill, `agent-config-audit`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Flags unscoped Bash allow rules and wildcard tools (SK001-R01).
- Flags arbitrary interpreters such as python -c, bash and sh (R02) and network tools without a domain (R03).
- Flags missing deny rules for .env, ~/.ssh, ~/.aws and *.pem (R04).
- Flags secrets inside the file (R05), always masked in the report, with a rotation plan.
- Proposes the smallest patch as a diff; nothing is changed without your confirmation.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review my .claude/settings.json: are my permissions too broad?"
- "I pasted a token into an approved command, what should I do?"
- "Harden the permissions of this repo before I share it."

You can also invoke it directly as `/agent-config-audit:agent-config-audit`. The step-by-step procedure Claude follows is in `skills/agent-config-audit/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install agent-config-audit
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
