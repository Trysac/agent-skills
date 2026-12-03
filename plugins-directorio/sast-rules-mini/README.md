# sast-rules-mini

Review Python code for ten security issues: eval/exec, shell=True, pickle, unsafe yaml, weak hashes, disabled TLS, hardcoded secrets, SQL built from strings, mktemp, debug=True. Claude searches and reads the code with written rules; nothing is executed.

This plugin packages one Claude skill, `sast-rules-mini`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Searches Python files for ten security patterns (PY001 to PY010) and reads the surrounding code to confirm each one.
- Resolves import aliases and honors reviewed suppressions marked with a nosast comment.
- Reports findings as path, line, severity and rule, summarised by severity.
- Suggests the safe alternative for each real finding and changes code only when you ask.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Do a security review of the Python files in src/."
- "Is there any eval, pickle or shell=True in this repo?"
- "Check my Flask app for SQL built from strings and debug mode."

You can also invoke it directly as `/sast-rules-mini:sast-rules-mini`. The step-by-step procedure Claude follows is in `skills/sast-rules-mini/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install sast-rules-mini
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
