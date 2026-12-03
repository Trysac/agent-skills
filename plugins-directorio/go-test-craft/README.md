# go-test-craft

Write and review idiomatic Go tests: table-driven subtests, t.Helper, t.Parallel, fuzz targets and -race checks, against ten written rules. Claude reads the code and applies the rules. Use when writing, reviewing or fixing *_test.go files, or when Go tests are flaky.

This plugin packages one Claude skill, `go-test-craft`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Writes table-driven tests with named subtests and useful got/want failure messages.
- Adds fuzz targets for parsers of []byte or string input.
- Reviews tests for missing t.Helper, time.Sleep, shared loop variables, missing assertions and t.Fatal from goroutines.
- Explains how to run the race detector in CI.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Write table-driven tests for ParseConfig."
- "Fuzz this parser."
- "This Go test is flaky, find out why."

You can also invoke it directly as `/go-test-craft:go-test-craft`. The step-by-step procedure Claude follows is in `skills/go-test-craft/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install go-test-craft
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
