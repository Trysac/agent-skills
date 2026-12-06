# design-doc-rfc-review

Review a design doc or RFC in Markdown: alternatives, risks, migration and rollback plan, success criteria, open questions and ownership. Reports gaps with section references. File-only. Use when reviewing a design doc or RFC before it is approved.

This plugin packages one Claude Code skill, `design-doc-rfc-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review a design doc or RFC in Markdown: alternatives, risks, migration and rollback plan, success criteria, open questions and ownership.
- Reports gaps with section references.
- File-only.
- Best used when reviewing a design doc or RFC before it is approved.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review this RFC for alternatives, risks and rollback."
- "Which sections of my design doc are missing?"
- "Is ownership and success criteria clear in this doc?"

You can also invoke it directly as `/design-doc-rfc-review:design-doc-rfc-review`. The step-by-step workflow Claude follows is in `skills/design-doc-rfc-review/SKILL.md`.

## Scope and limits

- Reviewing code that implements the design: use the stack review skill, such as spring-boot3-review or go-service-patterns.
- Turning product requirements into testable stories: use prd-acceptance-criteria-verifiable.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/design-doc-rfc-review/scripts/sections.sh` - Review a design doc: prints file:line: RULE message.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install design-doc-rfc-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
