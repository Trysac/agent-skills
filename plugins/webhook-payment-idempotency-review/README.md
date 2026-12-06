# webhook-payment-idempotency-review

Review payment webhook receivers and payment calls in Kotlin for signature checks, retries, duplicate events and reconciliation. Reads Kotlin/Java sources; provider-neutral. Use when reviewing payment webhooks or preventing duplicate charges.

This plugin packages one Claude Code skill, `webhook-payment-idempotency-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review payment webhook receivers and payment calls in Kotlin for signature checks, retries, duplicate events and reconciliation.
- Reads Kotlin/Java sources; provider-neutral.
- Best used when reviewing payment webhooks or preventing duplicate charges.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review this payment webhook receiver."
- "Could a retry cause a duplicate charge?"
- "Is the webhook signature verified?"

You can also invoke it directly as `/webhook-payment-idempotency-review:webhook-payment-idempotency-review`. The step-by-step workflow Claude follows is in `skills/webhook-payment-idempotency-review/SKILL.md`.

## Scope and limits

- Generic message consumers and outbox delivery: use outbox-idempotency.
- Payment provider account settings: the review reads Kotlin/Java sources, not provider dashboards.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/webhook-payment-idempotency-review/scripts/lite.awk` - SK088 lite checks R01, R04, R05 for one Kotlin/Java file.
- `skills/webhook-payment-idempotency-review/scripts/scan-lite.sh` - Lite scan: SK088-R01, SK088-R04 and SK088-R05 on...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install webhook-payment-idempotency-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
