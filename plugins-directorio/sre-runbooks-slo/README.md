# sre-runbooks-slo

Write incident runbooks and define SLOs, and write Prometheus multi-window burn-rate alert and recording rules from an SLO definition with runbook links. Use when defining SLOs, burn-rate alerts or incident runbooks.

This plugin packages one Claude skill, `sre-runbooks-slo`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Write incident runbooks and define SLOs, and write Prometheus multi-window burn-rate alert and recording rules from an SLO definition with runbook links.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/sre-runbooks-slo/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- Write an incident runbook for a paging or ticket alert.
- Define an availability or latency SLO (for example 99.9% over 30 days) in `slo.yaml`.
- Generate or check Prometheus multi-window burn-rate rules.

You can also invoke it directly as `/sre-runbooks-slo:sre-runbooks-slo`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install sre-runbooks-slo
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
