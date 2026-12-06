# jvm-enterprise-pack

Orchestrates a full JVM backend review: schema and indexes, tenant isolation, payment webhooks, consumer contracts and an incremental refactor plan. Use for end-to-end review of Spring, Java or Kotlin services.

This plugin packages one Claude Code skill, `jvm-enterprise-pack`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

This skill is an orchestrator: it routes work to component skills that are published as separate plugins in this marketplace, so install the ones you want to use alongside it.

## What it does

- Orchestrates a full JVM backend review: schema and indexes, tenant isolation, payment webhooks, consumer contracts and an incremental refactor plan.
- Best used when for end-to-end review of Spring, Java or Kotlin services.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Run a full review of this Spring backend."
- "Review schema, tenants, payments and contracts together."
- "Which review skills apply to this JVM project?"

You can also invoke it directly as `/jvm-enterprise-pack:jvm-enterprise-pack`. The step-by-step workflow Claude follows is in `skills/jvm-enterprise-pack/SKILL.md`.

## Scope and limits

- Detection is by file names; it can miss or over-match. Confirm the route with the user.
- Review the user's own code only. Nothing is compiled or executed.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/jvm-enterprise-pack/scripts/detect.sh` - Detect JVM stack markers from file names only and print a...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only file names under the project directory you pass; `detect.sh` never reads file contents.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install jvm-enterprise-pack@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
