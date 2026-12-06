# outbox-idempotency

Review messaging code and config for the transactional outbox, idempotent consumers, retries, DLQ and offset commits (Kafka and similar). Works on Kotlin/Java sources and properties files.

This plugin packages one Claude Code skill, `outbox-idempotency`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review messaging code and config for the transactional outbox, idempotent consumers, retries, DLQ and offset commits (Kafka and similar).
- Works on Kotlin/Java sources and properties files.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review my consumer for idempotency and offset commits."
- "Do I implement the transactional outbox correctly?"
- "Check retry and DLQ configuration in these properties files."

You can also invoke it directly as `/outbox-idempotency:outbox-idempotency`. The step-by-step workflow Claude follows is in `skills/outbox-idempotency/SKILL.md`.

## Scope and limits

- Payment and webhook handlers: use webhook-payment-idempotency-review.
- Timeouts and retries on synchronous calls: use resilience-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/outbox-idempotency/scripts/rules.awk`
- `skills/outbox-idempotency/scripts/scan.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install outbox-idempotency@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
