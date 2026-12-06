# iso42001-evidence-pack

Build an ISO/IEC 42001 AI management system pack: scope, AI policy and an evidence register mapped to clauses, with gaps. Not legal or certification advice; clause data carries a verification date. Use when drafting an ISO/IEC 42001 AI policy, scope or evidence register.

This plugin packages one Claude Code skill, `iso42001-evidence-pack`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

This skill is an orchestrator: it routes work to component skills that are published as separate plugins in this marketplace, so install the ones you want to use alongside it.

## What it does

- Build an ISO/IEC 42001 AI management system pack: scope, AI policy and an evidence register mapped to clauses, with gaps.
- Not legal or certification advice; clause data carries a verification date.
- Best used when drafting an ISO/IEC 42001 AI policy, scope or evidence register.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Draft an ISO/IEC 42001 AI policy and scope."
- "Build an evidence register mapped to clauses."
- "Which clauses have gaps in my aims.yaml?"

You can also invoke it directly as `/iso42001-evidence-pack:iso42001-evidence-pack`. The step-by-step workflow Claude follows is in `skills/iso42001-evidence-pack/SKILL.md`.

## Scope and limits

- A certification decision or audit opinion: the pack prepares evidence; a certification body decides.
- EU AI Act risk classification: use eu-ai-act-classification-dossier.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/iso42001-evidence-pack/scripts/gaps.sh` - gaps.sh: lite gap check for an aims.yaml file (SK055-R01,...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install iso42001-evidence-pack@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
