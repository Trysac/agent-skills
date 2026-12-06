# risk-based-test-strategy

Build a risk-based test strategy: score modules by impact and likelihood, compare with existing tests and rank what to test first instead of chasing a coverage percentage, with shown arithmetic. Use when deciding what to test first or setting a test strategy.

This plugin packages one Claude skill, `risk-based-test-strategy`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Build a risk-based test strategy: score modules by impact and likelihood, compare with existing tests and rank what to test first instead of chasing a coverage percentage, with shown arithmetic.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/risk-based-test-strategy/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "What should I test first?" or "we need a test strategy."
- "A minimum coverage target is being demanded."
- "Payments, auth or data modules have few tests."

You can also invoke it directly as `/risk-based-test-strategy:risk-based-test-strategy`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install risk-based-test-strategy
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
