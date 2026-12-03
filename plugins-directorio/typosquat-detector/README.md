# typosquat-detector

Flag PyPI and npm package names that imitate popular packages (homoglyphs, separator tricks, affixes, one-edit typos) and say which rule matched. Claude compares the names by reading them against a popular-names list. Use when the user reviews new dependencies.

This plugin packages one Claude skill, `typosquat-detector`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Compares candidate package names with a list of popular packages using four rules: homoglyph, separator, affix and one-edit distance.
- Reports which rule matched which target, and skips names that are the package itself.
- Works on names read from requirements.txt, pyproject.toml or package.json, or names you type.
- Reminds you to verify flagged packages on the registry before installing.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Is the package name reqeusts suspicious?"
- "Check the dependencies in requirements.txt for typosquats."
- "Review the new npm packages in this pull request."

You can also invoke it directly as `/typosquat-detector:typosquat-detector`. The step-by-step procedure Claude follows is in `skills/typosquat-detector/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install typosquat-detector
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
