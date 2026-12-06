# release-notes-for-stakeholders

Turn a git log and ticket export into customer-facing release notes and an executive summary, grouped by impact with plain language and flagged breaking changes. File-only. Use when writing release notes or a sprint summary for customers or leadership.

This plugin packages one Claude Code skill, `release-notes-for-stakeholders`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Turn a git log and ticket export into customer-facing release notes and an executive summary, grouped by impact with plain language and flagged breaking changes.
- File-only.
- Best used when writing release notes or a sprint summary for customers or leadership.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Turn this git log into customer-facing release notes."
- "Write an executive summary of this sprint."
- "Flag breaking changes without an action for users."

You can also invoke it directly as `/release-notes-for-stakeholders:release-notes-for-stakeholders`. The step-by-step workflow Claude follows is in `skills/release-notes-for-stakeholders/SKILL.md`.

## Scope and limits

- Deciding whether a change is breaking for API consumers: use api-breaking-change-policy.
- Developer-facing changelogs generated from commits: a conventional changelog tool fits better;

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/release-notes-for-stakeholders/scripts/check-notes.sh` - Lite checks on a release notes file: R01 jargon, R03...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install release-notes-for-stakeholders@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
