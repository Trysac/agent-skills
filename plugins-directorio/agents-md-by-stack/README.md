# agents-md-by-stack

Generate a minimal, verified AGENTS.md for Go, Rust, JVM or .NET repos by reading the project: real build, test and lint commands, no generic filler. Use when creating or auditing agent context files.

This plugin packages one Claude skill, `agents-md-by-stack`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Generate a minimal, verified AGENTS.md for Go, Rust, JVM or .NET repos by reading the project: real build, test and lint commands, no generic filler.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/agents-md-by-stack/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Create a minimal AGENTS.md for this Go, Rust, JVM or .NET project."
- "Extract the real build, test and lint commands from this repo."
- "Audit my AGENTS.md and remove generic filler and unverified commands."

You can also invoke it directly as `/agents-md-by-stack:agents-md-by-stack`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install agents-md-by-stack
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
