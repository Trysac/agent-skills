# outbox-idempotency

Review messaging code and config for the transactional outbox, idempotent consumers, retries, DLQ and offset commits (Kafka and similar) in Kotlin and Java sources. Use when reviewing event publishing or consumer reliability.

This plugin packages one Claude skill, `outbox-idempotency`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review messaging code and config for the transactional outbox, idempotent consumers, retries, DLQ and offset commits (Kafka and similar) in Kotlin and Java sources.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/outbox-idempotency/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review this Kafka or RabbitMQ producer or consumer for duplicate or lost messages."
- "Inspect @KafkaListener, KafkaProducer or enable.auto.commit settings."
- "A method writes to the database and calls send in the same function."

You can also invoke it directly as `/outbox-idempotency:outbox-idempotency`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install outbox-idempotency
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
