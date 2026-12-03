# sbom-diff

Compare two CycloneDX 1.4-1.6 JSON SBOMs and report added, removed, upgraded, downgraded components and license changes by purl. Use when the user has two SBOMs, asks what a release changed, or wants a CI gate on dependency changes.

This plugin packages one Claude Code skill, `sbom-diff`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Compares two CycloneDX 1.4-1.6 JSON SBOMs.
- Reports added, removed, upgraded and downgraded components and license changes, matched by purl.
- Supports a CI gate on dependency changes.
- Runs locally on files; no network access.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "What changed between these two SBOMs?"
- "List the components added in this release."
- "Gate CI on dependency changes."

You can also invoke it directly as `/sbom-diff:sbom-diff`. The step-by-step workflow Claude follows is in `skills/sbom-diff/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/sbom-diff/scripts/sbom_diff.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.10 or newer. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the two SBOM files you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module (the only URL-related import is `urllib.parse`, used to split strings, never to fetch).

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install sbom-diff@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
