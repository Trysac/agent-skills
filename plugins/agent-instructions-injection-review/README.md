# agent-instructions-injection-review

Review AGENTS.md, CLAUDE.md and your own skills for indirect prompt injection surfaces and dangerous instructions: hidden text, unbounded autonomy, untrusted content paths. Reports findings with line evidence. Use when editing agent instruction files or auditing a repo's skills for injection risk.

This plugin packages one Claude Code skill, `agent-instructions-injection-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Reviews AGENTS.md, CLAUDE.md, rules, skills and docs for text that could be used for indirect prompt injection.
- Detects hidden text such as HTML comments and zero-width characters, and flags dangerous instructions.
- Prints one finding per line with line evidence; the checklist covers the rules the script does not detect automatically.
- Suggests bounded rewrites for dangerous instructions without applying them.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review my AGENTS.md for prompt injection."
- "Does my CLAUDE.md contain dangerous instructions?"
- "Which files in my repo could a third party poison?"

You can also invoke it directly as `/agent-instructions-injection-review:agent-instructions-injection-review`. The step-by-step workflow Claude follows is in `skills/agent-instructions-injection-review/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/agent-instructions-injection-review/scripts/review.awk`
- `skills/agent-instructions-injection-review/scripts/review.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the file or directory you name. They do not search outside the paths you give them.

**Files written.** It never modifies or creates files in your project. It uses a temporary file or directory created with `mktemp` for intermediate output and removes it on exit; results are printed to standard output.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install agent-instructions-injection-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
