# pr-risk-rollback

Classify a pull request by risk from its diff (migrations, config, auth, public API, dependencies) and write a rollback plan. Use before merging or releasing, or when asked about blast radius.

This plugin packages one Claude Code skill, `pr-risk-rollback`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Classify a pull request by risk from its diff (migrations, config, auth, public API, dependencies) and write a rollback plan.
- Best used when before merging or releasing, or when asked about blast radius.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Classify the risk of this diff and write a rollback plan."
- "What is the blast radius of this pull request?"
- "Does this change touch migrations, auth or public API?"

You can also invoke it directly as `/pr-risk-rollback:pr-risk-rollback`. The step-by-step workflow Claude follows is in `skills/pr-risk-rollback/SKILL.md`.

## Scope and limits

- Planning the rollout of a whole release across environments: use deploy-plan-rollback.
- Schema changes that must run without downtime: use zero-downtime-migrations for the migration plan itself.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/pr-risk-rollback/scripts/classify.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install pr-risk-rollback@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
