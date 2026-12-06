# web-perf-budget-review

Review web performance from an exported Lighthouse JSON and page HTML: page weight, images, fonts, render-blocking resources, LCP candidates, and propose a performance budget. Use when a page loads slowly or a performance budget is needed from a Lighthouse report.

This plugin packages one Claude Code skill, `web-perf-budget-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review web performance from an exported Lighthouse JSON and page HTML: page weight, images, fonts, render-blocking resources, LCP candidates, and propose a performance budget.
- Best used when a page loads slowly or a performance budget is needed from a Lighthouse report.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review this Lighthouse JSON and propose a performance budget."
- "Why is my LCP slow?"
- "Find render-blocking resources in this HTML."

You can also invoke it directly as `/web-perf-budget-review:web-perf-budget-review`. The step-by-step workflow Claude follows is in `skills/web-perf-budget-review/SKILL.md`.

## Scope and limits

- Running Lighthouse: the skill reads an exported Lighthouse JSON; generate it first.
- Field data from real users: the review uses lab data; check CrUX or RUM for field metrics.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/web-perf-budget-review/scripts/check-html.awk` - Lite checks over an HTML file: SK072-R03 font-display,...
- `skills/web-perf-budget-review/scripts/check-report.awk` - Lite checks over an exported Lighthouse JSON: SK072-R01...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install web-perf-budget-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
