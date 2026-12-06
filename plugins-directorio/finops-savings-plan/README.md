# finops-savings-plan

Turn a cloud billing export and a resource inventory into a prioritized savings plan: rightsizing, reservations, scheduled shutdown and idle resources, with monthly savings estimates and shown arithmetic. Use when reducing a cloud bill from a billing export and resource inventory.

This plugin packages one Claude skill, `finops-savings-plan`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Turn a cloud billing export and a resource inventory into a prioritized savings plan: rightsizing, reservations, scheduled shutdown and idle resources, with monthly savings estimates and shown arithmetic.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/finops-savings-plan/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Help me reduce our cloud bill" with a cost export or inventory attached.
- "Should we buy reserved instances or a savings plan?"
- "Which resources can be shut down?"

You can also invoke it directly as `/finops-savings-plan:finops-savings-plan`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install finops-savings-plan
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
