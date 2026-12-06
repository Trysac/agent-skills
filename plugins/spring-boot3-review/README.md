# spring-boot3-review

Review Spring Boot 3 backends: @Transactional pitfalls, JPA N+1, Spring Security config, application properties, auth, idempotency and request limits. Use when reviewing Spring controllers, services or entities.

This plugin packages one Claude Code skill, `spring-boot3-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Reviews Spring Boot 3 backends for @Transactional pitfalls and JPA N+1 queries.
- Checks Spring Security configuration, application properties, auth, idempotency and request limits.
- Includes a scan script and a checklist for the rules a script cannot see.
- Works on source files only.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review this Spring controller and service."
- "Find N+1 problems in my JPA entities."
- "Audit my Spring Security configuration."

You can also invoke it directly as `/spring-boot3-review:spring-boot3-review`. The step-by-step workflow Claude follows is in `skills/spring-boot3-review/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/spring-boot3-review/scripts/scan.awk`
- `skills/spring-boot3-review/scripts/scan.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the source files or directories you name. They do not search outside the paths you give them.

**Files written.** It never modifies or creates files in your project. It uses a temporary file or directory created with `mktemp` for intermediate output and removes it on exit; results are printed to standard output.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install spring-boot3-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
