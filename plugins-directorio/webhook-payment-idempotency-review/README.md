# webhook-payment-idempotency-review

Review payment webhook receivers and payment calls in Kotlin for signature checks, retries, duplicate events and reconciliation. Provider-neutral. Use when reviewing payment webhooks or preventing duplicate charges.

This plugin packages one Claude skill, `webhook-payment-idempotency-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review payment webhook receivers and payment calls in Kotlin for signature checks, retries, duplicate events and reconciliation. Provider-neutral.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/webhook-payment-idempotency-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review my payment webhook" or "prevent duplicate charges."
- A controller receives an `event` and updates an order.
- Charge requests are sent without an `Idempotency-Key`.

You can also invoke it directly as `/webhook-payment-idempotency-review:webhook-payment-idempotency-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install webhook-payment-idempotency-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
