# analytics-tracking-plan

Create a product analytics tracking plan (events, properties, naming convention) and audit source code against it: unknown events, naming drift, missing or mistyped properties. Use when defining product analytics events or auditing tracking calls in code.

This plugin packages one Claude Code skill, `analytics-tracking-plan`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Create a product analytics tracking plan (events, properties, naming convention) and audit source code against it: unknown events, naming drift, missing or mistyped properties.
- Best used when defining product analytics events or auditing tracking calls in code.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Create a tracking plan for these product events."
- "Audit the code against our tracking plan."
- "Which events are unknown or misnamed?"

You can also invoke it directly as `/analytics-tracking-plan:analytics-tracking-plan`. The step-by-step workflow Claude follows is in `skills/analytics-tracking-plan/SKILL.md`.

## Scope and limits

- Personal data sent in event properties: review the logging and consent side with dpia-privacy-by-design.
- Configuring an analytics vendor or dashboards: the skill writes the plan and audits code, not vendor settings.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/analytics-tracking-plan/scripts/audit-lite.awk` - Reads grep output (file:line:text) and checks R01 and R02.
- `skills/analytics-tracking-plan/scripts/audit-lite.sh` - Lite audit, rules R01 and R02.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install analytics-tracking-plan@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
