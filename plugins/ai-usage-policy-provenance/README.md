# ai-usage-policy-provenance

Draft a team AI usage policy and a provenance convention for AI-generated code (commit trailers, PR labels, review rules), and check a repo against it. File-only, no network. Use when writing a team AI usage policy or deciding how to trace AI-generated code.

This plugin packages one Claude Code skill, `ai-usage-policy-provenance`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Draft a team AI usage policy and a provenance convention for AI-generated code (commit trailers, PR labels, review rules), and check a repo against it.
- File-only, no network.
- Best used when writing a team AI usage policy or deciding how to trace AI-generated code.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Draft a team AI usage policy."
- "Define commit trailers for AI-generated code."
- "Check this repo against our AI provenance convention."

You can also invoke it directly as `/ai-usage-policy-provenance:ai-usage-policy-provenance`. The step-by-step workflow Claude follows is in `skills/ai-usage-policy-provenance/SKILL.md`.

## Scope and limits

- Detecting AI-generated code without trailers or labels: the check reads declared provenance and cannot infer authorship.
- Security permissions of the coding agent: use agent-config-audit.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/ai-usage-policy-provenance/scripts/check.sh` - Lite check for rules SK058-R01..R07.
- `skills/ai-usage-policy-provenance/scripts/owner.awk` - Exit 0 when a line names a real owner or responsible...
- `skills/ai-usage-policy-provenance/scripts/review.awk` - Reads dates as YYYY-MM-DD (run with -F-).

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install ai-usage-policy-provenance@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
