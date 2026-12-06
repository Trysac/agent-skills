# spring-boot-2to3-migration

Plan and verify Spring Boot 2 to 3 migrations: javax to jakarta, Java 17, Spring Security 6, Hibernate 6 and property renames, as a phased plan with checks after each phase. Use when upgrading a Spring Boot 2 application to Spring Boot 3.

This plugin packages one Claude skill, `spring-boot-2to3-migration`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Plan and verify Spring Boot 2 to 3 migrations: javax to jakarta, Java 17, Spring Security 6, Hibernate 6 and property renames, as a phased plan with checks after each phase.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/spring-boot-2to3-migration/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- Migrate a Spring Boot 2.x project to 3.x.
- Replace `javax.persistence`, `javax.servlet` or `javax.validation` imports with `jakarta.*` without breaking JDK `javax.*` packages.
- Replace `WebSecurityConfigurerAdapter` or `antMatchers` with Spring Security 6 `SecurityFilterChain`.

You can also invoke it directly as `/spring-boot-2to3-migration:spring-boot-2to3-migration`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install spring-boot-2to3-migration
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
