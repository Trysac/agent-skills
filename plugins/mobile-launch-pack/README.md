# mobile-launch-pack

Routes mobile app work: reviews Compose, SwiftUI or Flutter code, then runs a store release gate for privacy, permissions and metadata. Use before submitting to App Store or Google Play.

This plugin packages one Claude Code skill, `mobile-launch-pack`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

This skill is an orchestrator: it routes work to component skills that are published as separate plugins in this marketplace, so install the ones you want to use alongside it.

## What it does

- Routes mobile app work: reviews Compose, SwiftUI or Flutter code, then runs a store release gate for privacy, permissions and metadata.
- Best used when before submitting to App Store or Google Play.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Prepare this app for submission to both stores."
- "Which mobile platforms does this repo target?"
- "Review my code, then run the release gate."

You can also invoke it directly as `/mobile-launch-pack:mobile-launch-pack`. The step-by-step workflow Claude follows is in `skills/mobile-launch-pack/SKILL.md`.

## Scope and limits

- Detection reads file names and a few text markers. It does not compile, run, or open the network.
- This skill does not give a consolidated verdict; each component skill reports its own findings.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/mobile-launch-pack/scripts/detect.sh` - Detects mobile platforms from project files.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Project files under the directory you pass, to detect which mobile platforms are present.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install mobile-launch-pack@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
