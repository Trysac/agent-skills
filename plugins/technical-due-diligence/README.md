# technical-due-diligence

Run an offline technical due diligence on a local repo: debt hotspots, dependency and test health, bus factor from git history, and a continuity cost range with stated assumptions. Use when inheriting or acquiring a codebase and its technical risk must be assessed.

This plugin packages one Claude Code skill, `technical-due-diligence`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Run an offline technical due diligence on a local repo: debt hotspots, dependency and test health, bus factor from git history, and a continuity cost range with stated assumptions.
- Best used when inheriting or acquiring a codebase and its technical risk must be assessed.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Do a technical due diligence of this repo."
- "What is the bus factor from git history?"
- "Estimate the cost of maintaining this inherited code."

You can also invoke it directly as `/technical-due-diligence:technical-due-diligence`. The step-by-step workflow Claude follows is in `skills/technical-due-diligence/SKILL.md`.

## Scope and limits

- Repos without git history: bus factor and churn come from the log, so those figures will be missing.
- Known CVEs in dependencies: run a vulnerability scanner; this review is offline.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/technical-due-diligence/scripts/gitstats.sh` - Bus factor from git history (rule SK059-R01).

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They run `git log` in read-only mode and no other program found in the files they read.

**Files read.** The repository you pass, including its git history through `git log`, which `gitstats.sh` runs in read-only mode (`git -C <repo> log --no-merges --format=%an`).

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install technical-due-diligence@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
