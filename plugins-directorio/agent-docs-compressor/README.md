# agent-docs-compressor

Compress SKILL.md, AGENTS.md and CLAUDE.md without losing instructions: find repeated lines and oversized sections, move rare detail into references/ with progressive disclosure, and verify the result with an instruction inventory and a diff. Claude works by reading the file.

This plugin packages one Claude skill, `agent-docs-compressor`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Estimates the token size of a context file and finds repeated lines (R01) and sections over 40 lines (R03).
- Builds a numbered inventory of every instruction before rewriting, so nothing is lost.
- Proposes a shorter rewrite that moves rare detail into references/ files.
- Shows a diff and the token saving; applies changes only after your approval.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Compress my CLAUDE.md without losing any rule."
- "My SKILL.md is too long, move parts to references/."
- "Remove redundancy from AGENTS.md and show me the diff."

You can also invoke it directly as `/agent-docs-compressor:agent-docs-compressor`. The step-by-step procedure Claude follows is in `skills/agent-docs-compressor/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install agent-docs-compressor
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
