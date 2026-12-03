# sarif-merge

Merge SARIF 2.1.0 logs from several scanners into one de-duplicated log and mark results new, unchanged or absent versus a baseline. Use when the user has several .sarif files or asks what a scan newly introduced.

This plugin packages one Claude Code skill, `sarif-merge`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.1, by José Miguel Gómez.

## What it does

- Merges SARIF 2.1.0 logs from several scanners into one de-duplicated log.
- Compares a scan with a baseline and marks results new, unchanged or absent.
- Can fail only when a scan introduces new results, for CI.
- Runs locally on files; no network access.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Merge these SARIF files into one."
- "What did this scan newly introduce versus the baseline?"
- "Fail CI only on new findings."

You can also invoke it directly as `/sarif-merge:sarif-merge`. The step-by-step workflow Claude follows is in `skills/sarif-merge/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/sarif-merge/scripts/sarif_merge.py`

**Language and dependencies.** The Python scripts use only the Python standard library (checked against their imports); there is nothing to `pip install`. They need Python 3.10 or newer. They do not import `subprocess` or run other programs.


**Files read.** The scripts read only the SARIF files you name. They do not search outside the paths you give them.

**Files written.** Writes the merged or compared SARIF log to the path you give with `--output`. It does not write anywhere else.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install sarif-merge@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
