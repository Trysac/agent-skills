# agent-instructions-injection-review

Review AGENTS.md, CLAUDE.md, rules, skills and docs for hidden text, instructions to skip confirmations, instructions to send project data to a URL, and other prompt-injection surfaces, then propose bounded rewrites. Claude reads the files and applies written rules. Use before trusting or sharing agent context files.

This plugin packages one Claude skill, `agent-instructions-injection-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Finds hidden text: invisible Unicode characters and HTML comments carrying instructions (R01).
- Finds instructions that skip confirmations or permissions (R02) and instructions that send project data to a URL (R05).
- Walks a checklist for executing downloaded content, unmarked third-party content, credential reads and unbounded autonomy (R03, R04, R06, R07).
- Proposes bounded rewrites; changes nothing until the owner confirms.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review my AGENTS.md for prompt injection."
- "Does my CLAUDE.md contain dangerous instructions?"
- "Which files in my repo could a third party poison?"

You can also invoke it directly as `/agent-instructions-injection-review:agent-instructions-injection-review`. The step-by-step procedure Claude follows is in `skills/agent-instructions-injection-review/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install agent-instructions-injection-review
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
