# genai-otel-instrumentation

Instrument LLM calls and tool calls with OpenTelemetry GenAI semantic conventions, and validate span names and attributes from exported OTLP JSON.

This plugin packages one Claude Code skill, `genai-otel-instrumentation`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Instrument LLM calls and tool calls with OpenTelemetry GenAI semantic conventions, and validate span names and attributes from exported OTLP JSON.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Instrument my LLM calls with OpenTelemetry GenAI conventions."
- "Validate the span names and attributes in this OTLP export."
- "Which GenAI attributes are missing from my traces?"

You can also invoke it directly as `/genai-otel-instrumentation:genai-otel-instrumentation`. The step-by-step workflow Claude follows is in `skills/genai-otel-instrumentation/SKILL.md`.

## Scope and limits

- Cost analysis of LLM usage: use llm-finops on exported usage logs.
- Setting up the collector, backend or dashboards: the skill covers span names and attributes, not observability infrastructure.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/genai-otel-instrumentation/scripts/check-attrs.sh` - Lite POSIX validator for OpenTelemetry GenAI OTLP JSON...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install genai-otel-instrumentation@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
