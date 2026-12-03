# skill-supply-guard

Audit a third-party skill folder before installing it: instruction overrides, hidden text, credential reads, network plus local reads, obfuscation, download-and-execute, writes outside the project and wide tool permissions. Claude reads the files and gives an install, review or reject verdict with evidence lines. Use before copying any downloaded skill into a skills folder.

This plugin packages one Claude skill, `skill-supply-guard`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Reads every text file of a downloaded skill and applies six pattern rules plus a manual checklist.
- Looks for instruction overrides, hidden text, credential reads, network use with local reads, obfuscation and download-and-execute.
- Checks writes outside the project, wide allowed-tools and non-text files.
- Gives an install, review or reject verdict, each finding with file and line; never runs anything from the skill.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Is this skill safe to install? I unzipped it to ~/Downloads/some-skill."
- "Audit this skill folder I downloaded before I copy it to .claude/skills."
- "Review the scripts in this third-party skill."

You can also invoke it directly as `/skill-supply-guard:skill-supply-guard`. The step-by-step procedure Claude follows is in `skills/skill-supply-guard/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install skill-supply-guard
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
