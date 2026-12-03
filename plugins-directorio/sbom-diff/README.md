# sbom-diff

Compare two CycloneDX 1.4-1.6 JSON SBOMs and report added, removed, upgraded, downgraded components and license changes by package URL. Claude reads both files and applies written matching rules.

This plugin packages one Claude skill, `sbom-diff`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Matches components across two CycloneDX SBOMs by normalised package URL, or by group and name.
- Reports added, removed, upgraded and downgraded components using SemVer precedence.
- Reports license changes and versions that cannot be compared.
- Leads with counts and the entries that deserve review; never modifies the SBOM files.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "What changed between sbom-1.0.json and sbom-1.1.json?"
- "Did this release downgrade any dependency or change a license?"
- "List the new components in the head SBOM."

You can also invoke it directly as `/sbom-diff:sbom-diff`. The step-by-step procedure Claude follows is in `skills/sbom-diff/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install sbom-diff
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
