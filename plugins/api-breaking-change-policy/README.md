# api-breaking-change-policy

Classify API contract changes as breaking, risky or safe and define a deprecation and versioning policy. Reads a change list or OpenAPI snippets; outputs a policy and per-change verdicts. Use when an API contract changes or a deprecation and versioning policy is needed.

This plugin packages one Claude Code skill, `api-breaking-change-policy`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Classify API contract changes as breaking, risky or safe and define a deprecation and versioning policy.
- Reads a change list or OpenAPI snippets; outputs a policy and per-change verdicts.
- Best used when an API contract changes or a deprecation and versioning policy is needed.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Classify these API changes as breaking, risky or safe."
- "Write a deprecation and versioning policy."
- "Is removing this field a breaking change?"

You can also invoke it directly as `/api-breaking-change-policy:api-breaking-change-policy`. The step-by-step workflow Claude follows is in `skills/api-breaking-change-policy/SKILL.md`.

## Scope and limits

- Writing the API documentation: use api-docs-diataxis.
- Verifying consumers against a provider: use contract-testing-pact.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/api-breaking-change-policy/scripts/r01.awk` - r01.awk - SK090-R01: a removed field, endpoint or enum...
- `skills/api-breaking-change-policy/scripts/r01.sh` - Finds SK090-R01 (removed field, endpoint or enum value) in...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install api-breaking-change-policy@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
