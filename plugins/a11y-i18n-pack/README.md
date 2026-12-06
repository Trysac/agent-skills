# a11y-i18n-pack

Orchestrates frontend release readiness: i18n extraction audit, WCAG 2.2 and European Accessibility Act conformance report, and web performance budget, ordered so fixes do not conflict.

This plugin packages one Claude Code skill, `a11y-i18n-pack`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

This skill is an orchestrator: it routes work to component skills that are published as separate plugins in this marketplace, so install the ones you want to use alongside it.

## What it does

- Orchestrates frontend release readiness: i18n extraction audit, WCAG 2.2 and European Accessibility Act conformance report, and web performance budget, ordered so fixes do not conflict.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Check this frontend for release readiness: i18n, WCAG and performance."
- "List the template and translation files."
- "In what order should I fix i18n and accessibility?"

You can also invoke it directly as `/a11y-i18n-pack:a11y-i18n-pack`. The step-by-step workflow Claude follows is in `skills/a11y-i18n-pack/SKILL.md`.

## Scope and limits

- Native mobile apps: use mobile-launch-pack.
- Only one concern: call i18n-extraction-audit, eaa-wcag-conformance-report or web-perf-budget-review directly.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/a11y-i18n-pack/scripts/list-templates.sh` - Usage: sh list-templates.sh <project-dir> Lists template...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only file names under the project directory you pass; `list-templates.sh` lists template and translation files by extension.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install a11y-i18n-pack@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
