# i18n-extraction-audit

Audit i18n readiness: hardcoded UI strings, concatenation, manual plurals, fixed date/currency formats, missing or mismatched translation keys. Use when preparing an app for translation or before sending strings to translators.

This plugin packages one Claude Code skill, `i18n-extraction-audit`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Audit i18n readiness: hardcoded UI strings, concatenation, manual plurals, fixed date/currency formats, missing or mismatched translation keys.
- Best used when preparing an app for translation or before sending strings to translators.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Find hardcoded UI strings in this app."
- "Which translation keys are missing or mismatched?"
- "Check plurals and date formats for i18n readiness."

You can also invoke it directly as `/i18n-extraction-audit:i18n-extraction-audit`. The step-by-step workflow Claude follows is in `skills/i18n-extraction-audit/SKILL.md`.

## Scope and limits

- Translating the strings: the audit finds extraction problems; it does not translate.
- Accessibility of the UI: use eaa-wcag-conformance-report.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/i18n-extraction-audit/scripts/scan.awk` - Lite i18n scanner, rules R01-R05.
- `skills/i18n-extraction-audit/scripts/scan.sh` - Lite i18n scanner for rules R01-R05.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install i18n-extraction-audit@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
