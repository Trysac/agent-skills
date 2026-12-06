# dpia-privacy-by-design

Draft a data protection impact assessment (GDPR, Peru Law 29733) from a processing description: purpose, lawful basis, risks, measures and residual risk. Not legal advice. Use when a data flow needs a DPIA or a privacy-by-design write-up.

This plugin packages one Claude skill, `dpia-privacy-by-design`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Draft a data protection impact assessment (GDPR, Peru Law 29733) from a processing description: purpose, lawful basis, risks, measures and residual risk. Not legal advice.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/dpia-privacy-by-design/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "I need a DPIA for this flow." or "Do I need an impact assessment?"
- "Write privacy by design for module X."
- "Processing record under Law 29733."

You can also invoke it directly as `/dpia-privacy-by-design:dpia-privacy-by-design`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install dpia-privacy-by-design
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
