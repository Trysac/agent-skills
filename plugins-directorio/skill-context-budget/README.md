# skill-context-budget

Estimate the per-turn token cost of installed skills, CLAUDE.md/AGENTS.md and MCP tool definitions from file sizes, then rank what to trim. Claude measures by listing and reading files. Use when context fills fast, before installing many skills, or when auditing context overhead.

This plugin packages one Claude skill, `skill-context-budget`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Separates always-loaded cost (skill names and descriptions, CLAUDE.md, AGENTS.md, MCP tool definitions) from on-demand cost.
- Ranks the biggest consumers with their share of the total and flags oversized descriptions, bodies, context files and MCP tools.
- Proposes trims ordered by saving per effort, and asks before touching any file.
- States the accuracy margin of the bytes-divided-by-4 estimate.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "How many tokens do my installed skills cost per turn?"
- "My context fills very fast, what should I cut first?"
- "Audit my CLAUDE.md and AGENTS.md by cost."

You can also invoke it directly as `/skill-context-budget:skill-context-budget`. The step-by-step procedure Claude follows is in `skills/skill-context-budget/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install skill-context-budget
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
