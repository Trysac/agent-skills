# dpia-privacy-by-design

Draft a data protection impact assessment (GDPR, Peru Law 29733) from a processing description: purpose, lawful basis, risks, measures, residual risk. Not legal advice; rules carry a verification date. Use when a data flow needs a DPIA or a privacy-by-design write-up.

This plugin packages one Claude Code skill, `dpia-privacy-by-design`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Draft a data protection impact assessment (GDPR, Peru Law 29733) from a processing description: purpose, lawful basis, risks, measures, residual risk.
- Not legal advice; rules carry a verification date.
- Best used when a data flow needs a DPIA or a privacy-by-design write-up.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Draft a DPIA for this processing description."
- "Do I need a DPIA for this data flow?"
- "Write a privacy-by-design summary with residual risk."

You can also invoke it directly as `/dpia-privacy-by-design:dpia-privacy-by-design`. The step-by-step workflow Claude follows is in `skills/dpia-privacy-by-design/SKILL.md`.

## Scope and limits

- A legal determination of lawful basis: the draft supports a privacy officer and is not legal advice.
- Finding personal data leaking into application logs: use pii-in-logs-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/dpia-privacy-by-design/scripts/needs-dpia.sh` - Lite pre-check for a DPIA.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install dpia-privacy-by-design@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
