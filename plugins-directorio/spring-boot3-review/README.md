# spring-boot3-review

Review Spring Boot 3 backends from source and application config: @Transactional pitfalls, JPA N+1, Spring Security config, secrets and Actuator exposure in application properties, idempotency and request limits, with an eight-rule checklist. Claude reads the files; nothing is run. Use on Spring controllers, services, entities and application.yml.

This plugin packages one Claude skill, `spring-boot3-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Checks @Transactional placement (private methods, controllers, self-invocation).
- Checks JPA N+1 risks such as EAGER collections and lazy access in loops, and unpaged findAll in controllers.
- Checks Spring Security config for permitAll on every request and CSRF disabled without reason.
- Checks application.yml and profiles for plain-text secrets (masked) and Actuator exposure, plus idempotency and request limits.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review this Spring controller and its service."
- "Why is this endpoint slow? I suspect N+1 queries."
- "Review application.yml for secrets and Actuator exposure."

You can also invoke it directly as `/spring-boot3-review:spring-boot3-review`. The step-by-step procedure Claude follows is in `skills/spring-boot3-review/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install spring-boot3-review
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
