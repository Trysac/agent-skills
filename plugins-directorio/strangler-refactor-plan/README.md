# strangler-refactor-plan

Break a large legacy refactor into small verifiable steps using the strangler pattern: seams, facades, parallel runs and rollback points, ranking coupling from Java sources. Use when planning a large legacy refactor or splitting a giant class.

This plugin packages one Claude skill, `strangler-refactor-plan`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Break a large legacy refactor into small verifiable steps using the strangler pattern: seams, facades, parallel runs and rollback points, ranking coupling from Java sources.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/strangler-refactor-plan/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- Plan the refactor of a module, apply the strangler pattern or split a giant class.
- A class has thousands of lines or many incoming dependencies.
- A gradual migration to another layer or service is needed.

You can also invoke it directly as `/strangler-refactor-plan:strangler-refactor-plan`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install strangler-refactor-plan
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
