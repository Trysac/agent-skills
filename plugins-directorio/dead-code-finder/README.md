# dead-code-finder

Find dead Python code (unused imports, functions, classes, methods, module variables and unreachable statements) with a fixed confidence per kind. Claude reads the source and searches for references; nothing is imported or executed.

This plugin packages one Claude skill, `dead-code-finder`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Lists unused imports (confidence 90), unused functions, classes, methods and module variables (60) and unreachable statements (100).
- Counts a name as used for attribute access, imports and identifier strings, and applies documented exemptions (dunders, tests, decorated functions).
- Guides you through verifying each candidate before removal and suggests a safe cleanup order.
- Edits files only when you ask.

## How to use

Ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Find unused functions and imports in src/."
- "List removal candidates in this package before the release."
- "Check that my pull request left no unreachable code."

You can also invoke it directly as `/dead-code-finder:dead-code-finder`. The step-by-step procedure Claude follows is in `skills/dead-code-finder/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## License

License: MIT. The full text is in the `LICENSE` file in this folder.
