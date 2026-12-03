# skill-trigger-writer

Write and test the description of a skill so agents pick it: action-verb formula under 250 characters, a Use when clause, positive and negative trigger phrases, and a lexical-overlap pre-check. Claude drafts and scores from written rules. Use when a skill never gets invoked or a description is vague or too long.

This plugin packages one Claude skill, `skill-trigger-writer`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Drafts a skill description with a proven formula: action verb, object, capabilities and a Use when clause under 250 characters.
- Checks an existing description for length, leading verb, missing Use when clause and generic wording.
- Scores positive and negative trigger phrases by lexical overlap as a pre-check.
- Reminds you to confirm activation in the real agent, since the score is only a smoke test.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "My skill never gets invoked, rewrite its description."
- "Is this description too vague or too long?"
- "Test whether these phrases would trigger my skill."

You can also invoke it directly as `/skill-trigger-writer:skill-trigger-writer`. The step-by-step procedure Claude follows is in `skills/skill-trigger-writer/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install skill-trigger-writer
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
