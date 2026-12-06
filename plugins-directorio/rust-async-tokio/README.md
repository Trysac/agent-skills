# rust-async-tokio

Review async Rust with tokio: blocking calls in the runtime, cancellation safety in select!, locks across await, unbounded channels, backpressure and shutdown. Use when reviewing async fn code and tokio tasks.

This plugin packages one Claude skill, `rust-async-tokio`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review async Rust with tokio: blocking calls in the runtime, cancellation safety in select!, locks across await, unbounded channels, backpressure and shutdown.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/rust-async-tokio/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- Runtime stalls, high tail latency or deadlocks under load.
- Reviewing `async fn`, `tokio::spawn`, `tokio::select!` or `mpsc::unbounded_channel`.
- Suspected `std::thread::sleep`, blocking `std::fs` calls or a `std::sync::MutexGuard` held across `.await`.

You can also invoke it directly as `/rust-async-tokio:rust-async-tokio`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install rust-async-tokio
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
