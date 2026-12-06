# dora-delivery-metrics-review

Compute DORA metrics (lead time, deploy frequency, change failure rate, recovery time) from provided CSV files, interpret the bands and propose actions. Offline; the user exports the data. Use when measuring DORA metrics or explaining a change in delivery performance.

This plugin packages one Claude Code skill, `dora-delivery-metrics-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Compute DORA metrics (lead time, deploy frequency, change failure rate, recovery time) from provided CSV files, interpret the bands and propose actions.
- Offline; the user exports the data.
- Best used when measuring DORA metrics or explaining a change in delivery performance.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Compute DORA metrics from these CSV exports."
- "Why did our lead time get worse?"
- "Which DORA band are we in?"

You can also invoke it directly as `/dora-delivery-metrics-review:dora-delivery-metrics-review`. The step-by-step workflow Claude follows is in `skills/dora-delivery-metrics-review/SKILL.md`.

## Scope and limits

- Pulling data from GitHub, GitLab or an incident tool: the skill is offline; export CSV files first.
- Individual performance evaluation: DORA metrics describe a delivery system, not people.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/dora-delivery-metrics-review/scripts/leadtime.sh` - leadtime.sh: lead time median plus rules SK063-R01, R05 and...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install dora-delivery-metrics-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
