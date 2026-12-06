# backup-dr-restore-runbook

Write and validate backup and disaster recovery runbooks from an inventory: RPO and RTO per system, restore steps, test cadence, and gaps between backup frequency and RPO. Use when writing a DR plan or checking backups against RPO and RTO.

This plugin packages one Claude skill, `backup-dr-restore-runbook`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Write and validate backup and disaster recovery runbooks from an inventory: RPO and RTO per system, restore steps, test cadence, and gaps between backup frequency and RPO.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/backup-dr-restore-runbook/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Write a disaster recovery plan."
- "Check our backups against RPO and RTO."
- "Prepare the backup section for an audit or insurance questionnaire."

You can also invoke it directly as `/backup-dr-restore-runbook:backup-dr-restore-runbook`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install backup-dr-restore-runbook
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
