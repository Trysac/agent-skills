# swiftui-ios-review

Review SwiftUI/iOS code: property wrappers and state, Swift 6 concurrency (MainActor, Sendable), view body performance and list identity. Use on .swift views and view models.

This plugin packages one Claude Code skill, `swiftui-ios-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review SwiftUI/iOS code: property wrappers and state, Swift 6 concurrency (MainActor, Sendable), view body performance and list identity.
- Best used when on .swift views and view models.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review this SwiftUI view for state and performance issues."
- "Are MainActor and Sendable used correctly?"
- "Check list identity in my views."

You can also invoke it directly as `/swiftui-ios-review:swiftui-ios-review`. The step-by-step workflow Claude follows is in `skills/swiftui-ios-review/SKILL.md`.

## Scope and limits

- The scanner is text analysis, not a compiler. It does not run Xcode, Instruments or the Swift compiler.
- R05 and R07 need the function and body context tracked by the Swift CLI; the shell scanner does not report them.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/swiftui-ios-review/scripts/scan.awk` - Lite scanner for swiftui-review rules R01 R02 R03 R04 R06...
- `skills/swiftui-ios-review/scripts/scan.sh` - Usage: sh scan.sh <file-or-dir> Lite scanner for SwiftUI...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install swiftui-ios-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
