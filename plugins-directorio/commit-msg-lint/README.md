# commit-msg-lint

Check and fix commit messages against Conventional Commits 1.0.0 with ten rules (C001-C010) and safe correction suggestions. Claude checks the message by reading it. Use when the user asks to write, review or validate a commit message, or to define commit message conventions.

This plugin packages one Claude skill, `commit-msg-lint`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Checks the header grammar, type, scope, length, trailing period, blank line and breaking-change footer (rules C001 to C010).
- Honors project conventions: allowed types, allowed scopes, required scope and maximum header length.
- Suggests a corrected message when a safe fix exists (type aliases, casing, spacing, one trailing period, blank line).
- Leaves judgement calls such as unknown types or long headers to the author.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Check this commit message: feat add login page."
- "Review my last three commit messages against Conventional Commits."
- "Set up a commit convention with types feat, fix, docs and required scopes."

You can also invoke it directly as `/commit-msg-lint:commit-msg-lint`. The step-by-step procedure Claude follows is in `skills/commit-msg-lint/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install commit-msg-lint
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
