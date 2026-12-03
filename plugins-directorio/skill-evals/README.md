# skill-evals

Design golden-case evals for a skill or agent, write anchored rubrics, and compare the exported results of two versions to detect regressions. Claude writes the case, rubric and results files and does the comparison by reading them. Provider-neutral. Use when writing test cases for a skill or comparing two skill versions.

This plugin packages one Claude skill, `skill-evals`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Designs a small suite of positive, negative and quality cases for a skill.
- Writes rubrics with anchors for 0, 0.5 and 1 so scores stay consistent across judges.
- Compares the exported results of two versions and reports regressions, improvements and missing results against a tolerance.
- Gives rules of thumb for keeping suites comparable over time.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Write test cases for my skill."
- "How do I know my new skill version is not worse than v1?"
- "Compare results-v1.jsonl and results-v2.jsonl."

You can also invoke it directly as `/skill-evals:skill-evals`. The step-by-step procedure Claude follows is in `skills/skill-evals/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install skill-evals
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
