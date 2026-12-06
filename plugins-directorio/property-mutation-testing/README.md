# property-mutation-testing

Guide property-based testing (jqwik, rapid, FsCheck) and mutation testing (PIT, Stryker.NET, go-mutesting): derive properties, configure tools and triage surviving mutants. Use when tests are weak and need property-based or mutation testing.

This plugin packages one Claude skill, `property-mutation-testing`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Guide property-based testing (jqwik, rapid, FsCheck) and mutation testing (PIT, Stryker.NET, go-mutesting): derive properties, configure tools and triage surviving mutants.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/property-mutation-testing/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Add property-based tests" or "derive jqwik, rapid or FsCheck properties."
- "Do my tests actually catch bugs?" or "set up mutation testing."
- "PIT mutants are surviving" or "triage surviving mutants."

You can also invoke it directly as `/property-mutation-testing:property-mutation-testing`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install property-mutation-testing
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
