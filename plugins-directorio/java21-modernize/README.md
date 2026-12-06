# java21-modernize

Modernize Java 8, 11 and 17 code to Java 21+ safely: records, sealed types, pattern matching, switch expressions and virtual threads, flagging semantic risks before changing code. Use when upgrading a Java codebase to Java 21 or reviewing modernization changes.

This plugin packages one Claude skill, `java21-modernize`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Modernize Java 8, 11 and 17 code to Java 21+ safely: records, sealed types, pattern matching, switch expressions and virtual threads, flagging semantic risks before changing code.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/java21-modernize/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Modernize this Java class or module to Java 17 or 21."
- Immutable DTOs with manual getters, `equals` and `hashCode`.
- Chains of `instanceof` followed by casts.

You can also invoke it directly as `/java21-modernize:java21-modernize`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install java21-modernize
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
