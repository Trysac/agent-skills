# hallucinated-dependency-check

Check dependency manifests and flag package names that look hallucinated or suspicious before installing, using written heuristics only. Use when an agent added dependencies or a package name looks unfamiliar.

This plugin packages one Claude skill, `hallucinated-dependency-check`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Check dependency manifests and flag package names that look hallucinated or suspicious before installing, using written heuristics only.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/hallucinated-dependency-check/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "An agent added or changed dependencies."
- "This package name looks plausible but unfamiliar."
- "Check the manifests right before I run an install."

You can also invoke it directly as `/hallucinated-dependency-check:hallucinated-dependency-check`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install hallucinated-dependency-check
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
