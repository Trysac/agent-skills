# ai-usage-policy-provenance

Draft a team AI usage policy and a provenance convention for AI-generated code (commit trailers, PR labels, review rules), and check a repo against it. Use when writing a team AI usage policy or deciding how to trace AI-generated code.

This plugin packages one Claude skill, `ai-usage-policy-provenance`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Draft a team AI usage policy and a provenance convention for AI-generated code (commit trailers, PR labels, review rules), and check a repo against it.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/ai-usage-policy-provenance/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Write the team AI usage policy."
- "How do we trace AI-generated code?"
- "What data must not go to an assistant?"

You can also invoke it directly as `/ai-usage-policy-provenance:ai-usage-policy-provenance`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install ai-usage-policy-provenance
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
