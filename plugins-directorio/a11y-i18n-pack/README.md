# a11y-i18n-pack

Orchestrates frontend release readiness in a fixed order: i18n extraction audit, WCAG 2.2 and European Accessibility Act conformance report, then web performance budget, so fixes do not conflict. Use when preparing a localized, accessible web frontend for release.

This plugin packages one Claude skill, `a11y-i18n-pack`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Orchestrates frontend release readiness in a fixed order: i18n extraction audit, WCAG 2.2 and European Accessibility Act conformance report, then web performance budget, so fixes do not conflict.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/a11y-i18n-pack/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Prepare this site for the European market."
- "Localize this site to other languages."
- "Do a full frontend quality pass: texts, accessibility, performance."

You can also invoke it directly as `/a11y-i18n-pack:a11y-i18n-pack`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install a11y-i18n-pack
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
