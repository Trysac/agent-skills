# web-perf-budget-review

Review web performance from an exported Lighthouse JSON and page HTML: page weight, images, fonts, render-blocking resources and LCP candidates, and propose a performance budget. Use when a page loads slowly or a performance budget is needed from a Lighthouse report.

This plugin packages one Claude skill, `web-perf-budget-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review web performance from an exported Lighthouse JSON and page HTML: page weight, images, fonts, render-blocking resources and LCP candidates, and propose a performance budget.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/web-perf-budget-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- A page loads slowly.
- An exported Lighthouse JSON report is available.
- A performance budget is requested.

You can also invoke it directly as `/web-perf-budget-review:web-perf-budget-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install web-perf-budget-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
