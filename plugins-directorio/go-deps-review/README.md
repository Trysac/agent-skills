# go-deps-review

Review Go dependencies from go.mod and go.sum: replace directives, vanity imports, pseudo-versions, retracted or deprecated modules and licenses, producing a risk report. Use when auditing Go module dependencies.

This plugin packages one Claude skill, `go-deps-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review Go dependencies from go.mod and go.sum: replace directives, vanity imports, pseudo-versions, retracted or deprecated modules and licenses, producing a risk report.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/go-deps-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review the dependencies in my go.mod."
- "Are there dangerous replace directives?"
- "Check for pseudo-versions or modules missing from go.sum."

You can also invoke it directly as `/go-deps-review:go-deps-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install go-deps-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
