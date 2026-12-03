# sast-rules-mini

Scan Python code for ten AST security issues: eval/exec, shell=True, pickle, unsafe yaml, weak hashes, disabled TLS, hardcoded secrets, SQL built from strings, mktemp, debug=True. Use when the user asks for a security scan or SARIF.

This plugin packages one Claude Code skill, `sast-rules-mini`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Scans Python code for ten AST-based security issues (PY001-PY010), plus PY000 for files that cannot be parsed.
- Covers eval/exec, shell=True, pickle, unsafe yaml, weak hashes, disabled TLS, hardcoded secrets, SQL built from strings, mktemp and debug=True.
- Resolves import aliases and outputs text or SARIF.
- Parses code with the standard-library ast module and never executes it.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Run a security scan on my Python code."
- "Give me a SARIF report for this repo."
- "Does my code use shell=True or pickle anywhere?"

You can also invoke it directly as `/sast-rules-mini:sast-rules-mini`. The step-by-step workflow Claude follows is in `skills/sast-rules-mini/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/sast-rules-mini/scripts/sast_rules_mini/__init__.py`
- `skills/sast-rules-mini/scripts/sast_rules_mini/__main__.py`
- `skills/sast-rules-mini/scripts/sast_rules_mini/errors.py`
- `skills/sast-rules-mini/scripts/sast_rules_mini/formatters.py`
- `skills/sast-rules-mini/scripts/sast_rules_mini/rules.py`
- `skills/sast-rules-mini/scripts/sast_rules_mini/scanner.py`
- `skills/sast-rules-mini/scripts/sast_scan.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.10 or newer. The package files under `scripts/` import each other, nothing else. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the Python files or directories you name. They do not search outside the paths you give them.

**Files written.** Writes the report to a file only when you pass `--output FILE`; otherwise it prints to standard output. It does not write anywhere else.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install sast-rules-mini@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
