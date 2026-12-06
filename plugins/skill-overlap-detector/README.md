# skill-overlap-detector

Detect installed skills that overlap or contradict: duplicate triggers, near-identical descriptions and opposing instructions. Use when many skills are installed or the agent picks the wrong one.

This plugin packages one Claude Code skill, `skill-overlap-detector`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Detect installed skills that overlap or contradict: duplicate triggers, near-identical descriptions and opposing instructions.
- Best used when many skills are installed or the agent picks the wrong one.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Which of my installed skills overlap or contradict each other?"
- "The agent keeps picking the wrong skill, find duplicate triggers."
- "Compare the descriptions of the skills in this folder."

You can also invoke it directly as `/skill-overlap-detector:skill-overlap-detector`. The step-by-step workflow Claude follows is in `skills/skill-overlap-detector/SKILL.md`.

## Scope and limits

- Fixing a single skill that never triggers: use skill-trigger-writer.
- Ranking skills by context cost: use skill-context-budget.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/skill-overlap-detector/scripts/overlap.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None that you keep. Some scripts create short-lived temporary files with `mktemp` in the system temporary directory and remove them on exit. Results go to standard output and standard error, and the files you point the skill at are never modified.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install skill-overlap-detector@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
