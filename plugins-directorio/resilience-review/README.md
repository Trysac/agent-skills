# resilience-review

Audit remote-call resilience in .NET, Java and Go: timeouts, retries with backoff and jitter, circuit breakers, bulkheads, retry amplification and idempotency of retried calls. Use when reviewing how a service handles failing dependencies.

This plugin packages one Claude skill, `resilience-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Audit remote-call resilience in .NET, Java and Go: timeouts, retries with backoff and jitter, circuit breakers, bulkheads, retry amplification and idempotency of retried calls.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/resilience-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review retries, timeouts, circuit breakers or bulkheads in this service."
- "These HttpClient, RestTemplate, WebClient or http.Client calls have no timeout."
- "Audit this Polly or Resilience4j config, or this manual retry loop."

You can also invoke it directly as `/resilience-review:resilience-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install resilience-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
