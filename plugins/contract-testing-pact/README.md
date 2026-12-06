# contract-testing-pact

Write and review consumer-provider contract tests (Pact style) for Kotlin/Java services: interactions, matchers, provider states and verification. Reads sources and pact JSON files. Use when writing consumer contracts or verifying a provider against them.

This plugin packages one Claude Code skill, `contract-testing-pact`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Write and review consumer-provider contract tests (Pact style) for Kotlin/Java services: interactions, matchers, provider states and verification.
- Reads sources and pact JSON files.
- Best used when writing consumer contracts or verifying a provider against them.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Write a consumer contract test for this client."
- "Which contracts have no provider verification?"
- "Replace literal dates and UUIDs with matchers."

You can also invoke it directly as `/contract-testing-pact:contract-testing-pact`. The step-by-step workflow Claude follows is in `skills/contract-testing-pact/SKILL.md`.

## Scope and limits

- Classifying breaking changes and versioning policy: use api-breaking-change-policy.
- Running a Pact broker or the verification: the skill reads sources and pact files; run verification in your build.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/contract-testing-pact/scripts/lint.sh` - Lite lint: SK092-R01 and SK092-R05 on a file or directory.
- `skills/contract-testing-pact/scripts/r01.awk` - SK092-R01 (lite): literal date, time or UUID where a type...
- `skills/contract-testing-pact/scripts/r05.sh` - SK092-R05 (lite): contracts whose provider has no...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** The sources and pact JSON files under the paths you pass; `lint.sh` calls the skill's own `r05.sh` from the same folder.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install contract-testing-pact@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
