# owasp-llm-checklist

Review LLM app code against the OWASP Top 10 for LLM Applications 2025: ten risky-pattern searches, ten review questions answered from the code, and a written report. Claude uses search and reading; nothing is executed. Use when asked for an LLM security or OWASP LLM review.

This plugin packages one Claude skill, `owasp-llm-checklist`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Searches Python, TypeScript and JavaScript code for ten risky patterns such as model output reaching eval or a shell, hard-coded keys and model calls without token limits.
- Answers ten review questions, one per OWASP LLM risk, citing file and line.
- Writes a report with a status per risk (failed, evidence-found, open, answered) and priorities.
- Masks any secret it finds and changes code only when you ask.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review this repo against the OWASP Top 10 for LLM Applications 2025."
- "Is my chatbot code vulnerable to prompt injection or unbounded consumption?"
- "Write an OWASP LLM report for ./src."

You can also invoke it directly as `/owasp-llm-checklist:owasp-llm-checklist`. The step-by-step procedure Claude follows is in `skills/owasp-llm-checklist/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install owasp-llm-checklist
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
