# mobile-store-release-gate

Pre-submission gate for App Store and Google Play: privacy manifest, permission strings, manifest flags, listing metadata limits and policy checklist. Not legal advice. Use before submitting a build.

This plugin packages one Claude Code skill, `mobile-store-release-gate`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Pre-submission gate for App Store and Google Play: privacy manifest, permission strings, manifest flags, listing metadata limits and policy checklist.
- Not legal advice.
- Best used when before submitting a build.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Run a pre-submission gate for the App Store and Google Play."
- "Check my privacy manifest and permission strings."
- "Do my listing metadata fields meet the limits?"

You can also invoke it directly as `/mobile-store-release-gate:mobile-store-release-gate`. The step-by-step workflow Claude follows is in `skills/mobile-store-release-gate/SKILL.md`.

## Scope and limits

- Text analysis, not a compiler or a store validator.
- Policy values come only from `policy-data.json`, which must be confirmed against the store pages before each submission.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/mobile-store-release-gate/scripts/gate.awk` - Lite store-gate scanner.
- `skills/mobile-store-release-gate/scripts/gate.sh` - Lite store gate.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install mobile-store-release-gate@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
