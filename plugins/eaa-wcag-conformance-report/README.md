# eaa-wcag-conformance-report

Audit HTML and templates against WCAG 2.2 AA and produce a per-criterion conformance report plus an accessibility statement draft for EAA. Not legal advice. Use when preparing an EU release that falls under the European Accessibility Act.

This plugin packages one Claude Code skill, `eaa-wcag-conformance-report`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Audit HTML and templates against WCAG 2.2 AA and produce a per-criterion conformance report plus an accessibility statement draft for EAA.
- Not legal advice.
- Best used when preparing an EU release that falls under the European Accessibility Act.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Audit these templates against WCAG 2.2 AA."
- "Draft an accessibility statement for the EAA."
- "Give me a per-criterion conformance report."

You can also invoke it directly as `/eaa-wcag-conformance-report:eaa-wcag-conformance-report`. The step-by-step workflow Claude follows is in `skills/eaa-wcag-conformance-report/SKILL.md`.

## Scope and limits

- A full conformance claim from the static scan alone: many WCAG criteria need manual and assistive technology testing.
- Native mobile apps: use android-compose-review, swiftui-ios-review or flutter-app-review for their accessibility checks.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/eaa-wcag-conformance-report/scripts/check.sh` - Lite scanner entry point: check.sh <path>.
- `skills/eaa-wcag-conformance-report/scripts/scan.awk` - Lite scanner for eight WCAG 2.2 AA heuristics.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install eaa-wcag-conformance-report@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
