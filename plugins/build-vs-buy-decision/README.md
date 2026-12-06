# build-vs-buy-decision

Compare build, buy and open-source options with 3-year TCO, risks and exit criteria from an options file, and write a decision memo. Arithmetic is deterministic with stated assumptions. Use when deciding whether to build, buy or adopt open source for a capability.

This plugin packages one Claude Code skill, `build-vs-buy-decision`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Compare build, buy and open-source options with 3-year TCO, risks and exit criteria from an options file, and write a decision memo.
- Arithmetic is deterministic with stated assumptions.
- Best used when deciding whether to build, buy or adopt open source for a capability.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Compare build, buy and open source with a 3-year TCO."
- "Write a decision memo from this options file."
- "What exit criteria should we set?"

You can also invoke it directly as `/build-vs-buy-decision:build-vs-buy-decision`. The step-by-step workflow Claude follows is in `skills/build-vs-buy-decision/SKILL.md`.

## Scope and limits

- Options with no cost data at all: the TCO arithmetic needs an options file with numbers; gather quotes first.
- Assessing an existing codebase you would inherit: use technical-due-diligence.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/build-vs-buy-decision/scripts/tco.sh` - tco.sh: 3-year TCO and rule checks (SK060-R01, R02, R06,...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install build-vs-buy-decision@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
