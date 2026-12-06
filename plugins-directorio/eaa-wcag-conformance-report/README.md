# eaa-wcag-conformance-report

Audit HTML and templates against WCAG 2.2 AA and produce a per-criterion conformance report plus an accessibility statement draft for the European Accessibility Act. Not legal advice. Use when preparing an EU release that falls under the EAA.

This plugin packages one Claude skill, `eaa-wcag-conformance-report`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Audit HTML and templates against WCAG 2.2 AA and produce a per-criterion conformance report plus an accessibility statement draft for the European Accessibility Act. Not legal advice.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/eaa-wcag-conformance-report/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Make a WCAG or EAA conformance report."
- "Prepare the accessibility statement."
- "Review these HTML, Vue, Svelte, Razor or Jinja templates before an EU launch."

You can also invoke it directly as `/eaa-wcag-conformance-report:eaa-wcag-conformance-report`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install eaa-wcag-conformance-report
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
