# error-handling-review

Review error handling in Go (errors.Is/As, wrapping), Rust (Result, thiserror, anyhow, unwrap) and Kotlin (Result, exceptions, coroutine cancellation) against a written checklist. Claude reads the source and reports findings by rule.

This plugin packages one Claude skill, `error-handling-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Go: finds discarded errors, direct err == comparisons, wrapping without %w and type assertions that should be errors.As.
- Rust: finds unwrap and expect outside tests and advises thiserror versus anyhow.
- Kotlin: finds empty or log-only catch blocks and swallowed coroutine cancellation.
- Proposes the idiomatic fix and a test for each error path.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review the error handling in internal/ (Go)."
- "Remove the unwrap calls in my Rust crate, safely."
- "Audit the catch blocks and runCatching in this Kotlin module."

You can also invoke it directly as `/error-handling-review:error-handling-review`. The step-by-step procedure Claude follows is in `skills/error-handling-review/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install error-handling-review
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
