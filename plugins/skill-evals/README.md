# skill-evals

Design golden-case evals for a skill or agent, define rubrics, and compare runs of two versions to detect regressions. Provider-neutral; works on exported result files. Use when changing a skill or agent prompt and needing proof it did not regress.

This plugin packages one Claude Code skill, `skill-evals`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Designs golden-case evals for a skill or agent and defines rubrics.
- Appends cases to a JSONL cases file with a helper script.
- Compares the results of two versions to detect regressions.
- Provider-neutral: it works on exported result files and never calls a model.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Design evals for my skill."
- "Add a negative test case to my cases file."
- "Compare these two result files for regressions."

You can also invoke it directly as `/skill-evals:skill-evals`. The step-by-step workflow Claude follows is in `skills/skill-evals/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/skill-evals/scripts/compare.awk`
- `skills/skill-evals/scripts/new-case.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the cases and results files you name. They do not search outside the paths you give them.

**Files written.** `new-case.sh` appends one JSON line to the cases file you name (creating it if missing). `compare.awk` writes nothing. It does not write anywhere else.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install skill-evals@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
