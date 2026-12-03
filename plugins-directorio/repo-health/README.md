# repo-health

Score a local repository on docs, tests, CI, security and maintenance with ten weighted checks and an A-F grade. Claude inspects the files by listing and reading them. Use when the user asks how healthy, complete or well maintained a repository is, or what basics it lacks.

This plugin packages one Claude skill, `repo-health`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Runs ten weighted presence checks: README, license, contributing guide, security policy, tests, CI, test command in CI, secret-like tracked files, dependency updates and recent activity.
- Combines them into a 0-100 score, per-category scores and an A to F grade.
- Lists failing checks by weight, with the quickest fixes first.
- Creates or edits files only when you ask.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "How healthy is this repository?"
- "Before I open-source this project, what basics is it missing?"
- "Score ./my-project and tell me the fastest wins."

You can also invoke it directly as `/repo-health:repo-health`. The step-by-step procedure Claude follows is in `skills/repo-health/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install repo-health
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
