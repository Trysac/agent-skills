# java21-modernize

Modernize Java 8/11/17 code to Java 21+ safely: records, sealed types, pattern matching, switch expressions, virtual threads. Flags semantic risks before changing code. Use when upgrading a Java codebase to Java 21 or reviewing modernization changes.

This plugin packages one Claude Code skill, `java21-modernize`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Modernize Java 8/11/17 code to Java 21+ safely: records, sealed types, pattern matching, switch expressions, virtual threads.
- Flags semantic risks before changing code.
- Best used when upgrading a Java codebase to Java 21 or reviewing modernization changes.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Modernize this Java 11 code to Java 21 safely."
- "Can these classes become records or sealed types?"
- "Which virtual-thread risks does this code have?"

You can also invoke it directly as `/java21-modernize:java21-modernize`. The step-by-step workflow Claude follows is in `skills/java21-modernize/SKILL.md`.

## Scope and limits

- Upgrading Spring Boot 2 to 3 together with the JDK: use spring-boot-2to3-migration, which covers jakarta and Spring Security 6.
- Reviewing Spring-specific pitfalls in already modern code: use spring-boot3-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/java21-modernize/scripts/scan-lite.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install java21-modernize@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
