# diff-coverage

Measure test coverage of only the lines a change adds, by reading a unified diff together with a Cobertura XML or coverage.py JSON report and joining them by file and line number. Claude does the join by reading both files.

This plugin packages one Claude skill, `diff-coverage`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Computes the line numbers added by a unified diff.
- Joins them with a Cobertura XML or coverage.py JSON report to count covered and missing changed lines per file.
- Reports the overall diff coverage percentage, unmeasured files and the exact missing lines.
- Suggests which test would exercise each missing line, and can express the result as a pull request table.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "What is the diff coverage of change.patch with coverage.xml?"
- "Are the new lines in this PR tested? Here are the diff and coverage.json."
- "Make a markdown table of the uncovered changed lines for the PR."

You can also invoke it directly as `/diff-coverage:diff-coverage`. The step-by-step procedure Claude follows is in `skills/diff-coverage/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install diff-coverage
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
