# owasp-llm-checklist

Review LLM app code against the OWASP Top 10 for LLM Applications 2025. Runs a static scan for 10 risky patterns, answers 10 review questions from the code and writes a report. Use when asked for an LLM security or OWASP LLM review.

This plugin packages one Claude Code skill, `owasp-llm-checklist`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Reviews LLM application code against the OWASP Top 10 for LLM Applications 2025.
- Runs a static scan for ten risky code patterns in .py, .ts and .js files.
- Guides answering ten review questions from the code and writing a report with a status per risk.
- Masks key-like strings in excerpts and never follows symlinks.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Run an OWASP LLM Top 10 review of this repo."
- "Is my LLM app vulnerable to prompt injection?"
- "Give me an LLM security report for this code base."

You can also invoke it directly as `/owasp-llm-checklist:owasp-llm-checklist`. The step-by-step workflow Claude follows is in `skills/owasp-llm-checklist/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/owasp-llm-checklist/scripts/scan.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.10 or newer. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the source files under the root directory you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install owasp-llm-checklist@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
