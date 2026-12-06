# spring-boot-2to3-migration

Plan and verify Spring Boot 2 to 3 migrations: javax to jakarta, Java 17, Spring Security 6, Hibernate 6, property renames. Phased plan with checks after each phase. Use when upgrading a Spring Boot 2 application to Spring Boot 3.

This plugin packages one Claude Code skill, `spring-boot-2to3-migration`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Plan and verify Spring Boot 2 to 3 migrations: javax to jakarta, Java 17, Spring Security 6, Hibernate 6, property renames.
- Phased plan with checks after each phase.
- Best used when upgrading a Spring Boot 2 application to Spring Boot 3.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Plan the Spring Boot 2 to 3 migration for this project."
- "Find javax imports that must become jakarta."
- "Give me a phased plan with checks after each phase."

You can also invoke it directly as `/spring-boot-2to3-migration:spring-boot-2to3-migration`. The step-by-step workflow Claude follows is in `skills/spring-boot-2to3-migration/SKILL.md`.

## Scope and limits

- Applications already on Spring Boot 3: use spring-boot3-review.
- Language-level modernization without a framework upgrade: use java21-modernize.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/spring-boot-2to3-migration/scripts/scan-lite.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install spring-boot-2to3-migration@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
