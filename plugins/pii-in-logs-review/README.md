# pii-in-logs-review

Review C# logging code for personal data and secrets leaking into logs: interpolated values, whole-object logging, headers and exceptions. Never prints the matched value, only file, line and rule. Use when auditing C# logging for personal data or secrets.

This plugin packages one Claude Code skill, `pii-in-logs-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review C# logging code for personal data and secrets leaking into logs: interpolated values, whole-object logging, headers and exceptions.
- Never prints the matched value, only file, line and rule.
- Best used when auditing C# logging for personal data or secrets.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Audit this C# logging code for personal data."
- "Is whole-object logging leaking secrets?"
- "Check exception and header logging."

You can also invoke it directly as `/pii-in-logs-review:pii-in-logs-review`. The step-by-step workflow Claude follows is in `skills/pii-in-logs-review/SKILL.md`.

## Scope and limits

- Logging code in languages other than C#: the rules target C#.
- Secrets in infrastructure files: use iac-secrets-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/pii-in-logs-review/scripts/scan.awk` - Lite heuristic review of C# logging calls: R01 and R03.
- `skills/pii-in-logs-review/scripts/scan.sh` - Lite review of C# logging code (R01, R03).

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install pii-in-logs-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
