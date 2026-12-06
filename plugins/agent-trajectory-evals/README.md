# agent-trajectory-evals

Evaluate agent trajectories from exported transcripts: tool-call sequence, redundant steps, loops and policy violations, with a deterministic report and rubric for the final outcome.

This plugin packages one Claude Code skill, `agent-trajectory-evals`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Evaluate agent trajectories from exported transcripts: tool-call sequence, redundant steps, loops and policy violations, with a deterministic report and rubric for the final outcome.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Evaluate this exported agent transcript for loops and redundant steps."
- "Did the agent violate any policy in this trajectory?"
- "Write a rubric for the final outcome of these runs."

You can also invoke it directly as `/agent-trajectory-evals:agent-trajectory-evals`. The step-by-step workflow Claude follows is in `skills/agent-trajectory-evals/SKILL.md`.

## Scope and limits

- Comparing two versions of a skill on golden cases: use skill-evals.
- Live monitoring of agents in production: instrument them with genai-otel-instrumentation; this skill reads exported transcripts.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/agent-trajectory-evals/scripts/check-lite.sh`
- `skills/agent-trajectory-evals/scripts/loops.awk` - POSIX awk script to detect SK028-R02 (consecutive repeats)...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install agent-trajectory-evals@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
