# skill-portability

Convert and validate a skill across Claude Code, Codex and Cursor: paths, frontmatter fields and rule formats, with a compatibility matrix. Use when publishing one skill for several agents or fixing cross-platform layout.

This plugin packages one Claude skill, `skill-portability`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Convert and validate a skill across Claude Code, Codex and Cursor: paths, frontmatter fields and rule formats, with a compatibility matrix.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/skill-portability/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- Converting a skill from Claude Code to Codex or Cursor.
- Checking whether an existing skill folder works across other agents.
- Consulting the compatibility matrix across agents.

You can also invoke it directly as `/skill-portability:skill-portability`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install skill-portability
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
