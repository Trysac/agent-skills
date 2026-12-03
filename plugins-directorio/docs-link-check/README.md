# docs-link-check

Check Markdown docs offline for broken relative links, case-sensitive path mismatches, missing heading anchors and links that escape the root. Claude reads the files and resolves the links; no network requests are made.

This plugin packages one Claude skill, `docs-link-check`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Finds relative links to files that do not exist, with exact-case path comparison (missing_file).
- Finds links to heading anchors that do not exist, using GitHub-style heading slugs (missing_anchor).
- Finds links that climb above the documentation root (outside_root).
- Lists external URLs for manual review without fetching them.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Check the links in README.md and docs/."
- "I renamed some files and headings; which links broke?"
- "Find links that work on my Mac but would break on Linux."

You can also invoke it directly as `/docs-link-check:docs-link-check`. The step-by-step procedure Claude follows is in `skills/docs-link-check/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install docs-link-check
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
