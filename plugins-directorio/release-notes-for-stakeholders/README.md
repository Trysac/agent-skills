# release-notes-for-stakeholders

Turn a git log and ticket export into customer-facing release notes and an executive summary, grouped by impact with plain language and flagged breaking changes. Use when writing release notes or a sprint summary for customers or leadership.

This plugin packages one Claude skill, `release-notes-for-stakeholders`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Turn a git log and ticket export into customer-facing release notes and an executive summary, grouped by impact with plain language and flagged breaking changes.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/release-notes-for-stakeholders/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Write the release notes."
- "Summarise this sprint for leadership."
- "Explain what changed for customers."

You can also invoke it directly as `/release-notes-for-stakeholders:release-notes-for-stakeholders`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install release-notes-for-stakeholders
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
