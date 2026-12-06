# agentic-top10-review

Review agent application code against the OWASP Agentic AI Top 10 (not the LLM Top 10): tool misuse, memory poisoning, privilege, goal hijack and inter-agent trust, mapped to repo locations. Use when reviewing an agent application's code for agent-specific security risks.

This plugin packages one Claude skill, `agentic-top10-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review agent application code against the OWASP Agentic AI Top 10 (not the LLM Top 10): tool misuse, memory poisoning, privilege, goal hijack and inter-agent trust, mapped to repo locations.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/agentic-top10-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review my agent against the OWASP Agentic Top 10."
- "What agentic risks does this code have?"
- "Map my agent app to risks."

You can also invoke it directly as `/agentic-top10-review:agentic-top10-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install agentic-top10-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
