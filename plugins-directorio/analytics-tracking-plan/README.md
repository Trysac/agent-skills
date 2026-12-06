# analytics-tracking-plan

Create a product analytics tracking plan (events, properties, naming convention) and audit source code against it for unknown events, naming drift and missing or mistyped properties. Use when defining product analytics events or auditing tracking calls in code.

This plugin packages one Claude skill, `analytics-tracking-plan`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Create a product analytics tracking plan (events, properties, naming convention) and audit source code against it for unknown events, naming drift and missing or mistyped properties.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/analytics-tracking-plan/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Define the events and a naming convention for our analytics."
- "Our track() calls have inconsistent names (SignUp, sign_up, signup)."
- "Dashboards show duplicated events."

You can also invoke it directly as `/analytics-tracking-plan:analytics-tracking-plan`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install analytics-tracking-plan
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
