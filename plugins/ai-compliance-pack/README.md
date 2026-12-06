# ai-compliance-pack

Orchestrates AI compliance work: EU AI Act classification, DPIA, AI-BOM and system card, ISO 42001 evidence and team AI usage policy, from one shared system profile. Use before audits or enterprise sales.

This plugin packages one Claude Code skill, `ai-compliance-pack`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

This skill is an orchestrator: it routes work to component skills that are published as separate plugins in this marketplace, so install the ones you want to use alongside it.

## What it does

- Orchestrates AI compliance work: EU AI Act classification, DPIA, AI-BOM and system card, ISO 42001 evidence and team AI usage policy, from one shared system profile.
- Best used when before audits or enterprise sales.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Prepare our AI compliance work from one system profile."
- "Check my system profile for contradictions."
- "Route me through the compliance skills before an audit."

You can also invoke it directly as `/ai-compliance-pack:ai-compliance-pack`. The step-by-step workflow Claude follows is in `skills/ai-compliance-pack/SKILL.md`.

## Scope and limits

- Legal advice or a final determination: the pack collects evidence; counsel decides.
- One framework only: call eu-ai-act-classification-dossier, dpia-privacy-by-design or iso42001-evidence-pack directly.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/ai-compliance-pack/scripts/profile-check.sh` - Usage: sh profile-check.sh <profile.md> Checks that a...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the system profile file you pass to `profile-check.sh`.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install ai-compliance-pack@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
