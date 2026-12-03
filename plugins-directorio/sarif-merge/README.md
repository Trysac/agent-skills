# sarif-merge

Merge SARIF 2.1.0 logs from several scanners into one de-duplicated log and mark results new, unchanged or absent versus a baseline. Claude does this by reading the files, so it suits small and medium logs.

This plugin packages one Claude skill, `sarif-merge`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Merges several SARIF 2.1.0 logs into one, grouping runs by tool and version and merging rule tables.
- Removes duplicate results using fingerprints, or rule, location and message.
- Compares a scan with a baseline and marks results as new, unchanged or absent.
- Reports the counts and the most relevant new results; never edits the input files.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Merge semgrep.sarif and gitleaks.sarif into one log."
- "Which findings in current.sarif are new compared with baseline.sarif?"
- "Count duplicates across these three SARIF files."

You can also invoke it directly as `/sarif-merge:sarif-merge`. The step-by-step procedure Claude follows is in `skills/sarif-merge/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install sarif-merge
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
