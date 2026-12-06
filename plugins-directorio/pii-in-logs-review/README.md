# pii-in-logs-review

Review C# logging code for personal data and secrets leaking into logs: interpolated values, whole-object logging, headers and exceptions. Reports file, line and rule only, never the value. Use when auditing C# logging for personal data or secrets.

This plugin packages one Claude skill, `pii-in-logs-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review C# logging code for personal data and secrets leaking into logs: interpolated values, whole-object logging, headers and exceptions. Reports file, line and rule only, never the value.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/pii-in-logs-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Check whether we log personal data" or "log audit."
- Privacy audit preparation.
- Code such as `_logger.LogInformation($"...{user}")`, Serilog `{@Request}`, logging of `Authorization`, request bodies or exceptions with data.

You can also invoke it directly as `/pii-in-logs-review:pii-in-logs-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install pii-in-logs-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
