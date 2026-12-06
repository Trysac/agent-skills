# build-vs-buy-decision

Compare build, buy and open-source options with 3-year TCO, risks and exit criteria from an options file, and write a decision memo with stated assumptions. Use when deciding whether to build, buy or adopt open source for a capability.

This plugin packages one Claude skill, `build-vs-buy-decision`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Compare build, buy and open-source options with 3-year TCO, risks and exit criteria from an options file, and write a decision memo with stated assumptions.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/build-vs-buy-decision/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Do we build or buy this?"
- "Compare the 3-year TCO."
- "Write the decision memo."

You can also invoke it directly as `/build-vs-buy-decision:build-vs-buy-decision`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install build-vs-buy-decision
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
