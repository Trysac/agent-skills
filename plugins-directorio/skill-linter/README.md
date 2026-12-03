# skill-linter

Review agent skill folders (SKILL.md) for frontmatter, name, description limits, trigger cues, body length and broken links using ten written rules (S000-S009). Claude reads the skill files and reports findings by file, line and rule. Use when the user asks to validate, review or fix a SKILL.md before publishing.

This plugin packages one Claude skill, `skill-linter`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Checks the frontmatter: fences, required name and description, name format and folder match, length limits and reserved words.
- Warns when a description has no trigger cue or a body is longer than 500 lines.
- Checks relative links for missing targets and links that escape the skill folder.
- Proposes a fix for each rule while keeping the meaning of the description.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review my SKILL.md before I publish it."
- "Validate all the skills under .claude/skills."
- "Why is my skill description flagged?"

You can also invoke it directly as `/skill-linter:skill-linter`. The step-by-step procedure Claude follows is in `skills/skill-linter/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install skill-linter
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
