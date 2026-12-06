# hallucinated-dependency-check

Check dependency manifests offline and flag package names that look hallucinated or suspicious before installing. Uses local heuristics and a bundled data file only; makes no network calls. Use when an agent added dependencies or a package name looks unfamiliar.

This plugin packages one Claude Code skill, `hallucinated-dependency-check`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Check dependency manifests offline and flag package names that look hallucinated or suspicious before installing.
- Uses local heuristics and a bundled data file only; makes no network calls.
- Best used when an agent added dependencies or a package name looks unfamiliar.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Check the packages my agent added for suspicious names."
- "Do these dependencies have lockfile entries?"
- "Is this package name likely hallucinated?"

You can also invoke it directly as `/hallucinated-dependency-check:hallucinated-dependency-check`. The step-by-step workflow Claude follows is in `skills/hallucinated-dependency-check/SKILL.md`.

## Scope and limits

- Calls to functions that do not exist in a real package: use api-hallucination-check.
- Known vulnerabilities: use a vulnerability scanner; the check makes no network calls.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/hallucinated-dependency-check/scripts/check-all.sh`
- `skills/hallucinated-dependency-check/scripts/names.awk`
- `skills/hallucinated-dependency-check/scripts/r01-filler.sh`
- `skills/hallucinated-dependency-check/scripts/r03-lock.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** The dependency manifests and lockfiles under the directory you pass, plus the small data file of known package names bundled with the skill.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install hallucinated-dependency-check@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
