# flutter-app-review

Review Flutter code: widget composition, setState scope, lazy lists, controller disposal, async context safety and Semantics. Use when reviewing Flutter widgets and State classes in Dart.

This plugin packages one Claude Code skill, `flutter-app-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review Flutter code: widget composition, setState scope, lazy lists, controller disposal, async context safety and Semantics.
- Best used when reviewing Flutter widgets and State classes in Dart.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review these Flutter widgets for setState scope."
- "Are controllers disposed correctly?"
- "Check async context safety in this State class."

You can also invoke it directly as `/flutter-app-review:flutter-app-review`. The step-by-step workflow Claude follows is in `skills/flutter-app-review/SKILL.md`.

## Scope and limits

- Native Android or iOS code: use android-compose-review or swiftui-ios-review.
- Store submission checks: use mobile-store-release-gate.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/flutter-app-review/scripts/review.awk` - Lite review scanner for rules R01, R03, R04 and R06.
- `skills/flutter-app-review/scripts/scan.sh` - Lite scanner for the Flutter review skill.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install flutter-app-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
