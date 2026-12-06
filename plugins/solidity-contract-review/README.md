# solidity-contract-review

Defensive static review of your own Solidity contracts: reentrancy, access control, unchecked arithmetic and unsafe calls. Reads .sol files only; never deploys or touches a chain. Use when reviewing your own Solidity contracts before a deployment or audit.

This plugin packages one Claude Code skill, `solidity-contract-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Defensive static review of your own Solidity contracts: reentrancy, access control, unchecked arithmetic and unsafe calls.
- Reads .sol files only; never deploys or touches a chain.
- Best used when reviewing your own Solidity contracts before a deployment or audit.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review my Solidity contract for reentrancy."
- "Check access control and unchecked arithmetic."
- "Which external calls are unsafe?"

You can also invoke it directly as `/solidity-contract-review:solidity-contract-review`. The step-by-step workflow Claude follows is in `skills/solidity-contract-review/SKILL.md`.

## Scope and limits

- Contracts you do not own: the review is defensive and scoped to your own code.
- A replacement for a professional audit or formal verification: the static scan is a pre-audit check.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/solidity-contract-review/scripts/scan.awk` - Lite heuristics for SK086-R01, SK086-R03 and SK086-R06...
- `skills/solidity-contract-review/scripts/scan.sh` - Lite scanner for SK086-R01, SK086-R03 and SK086-R06.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install solidity-contract-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
