# agentic-top10-review

Review agent application code against the OWASP Agentic AI Top 10 (not the LLM Top 10): tool misuse, memory poisoning, privilege, goal hijack, inter-agent trust. Maps findings to repo locations.

This plugin packages one Claude Code skill, `agentic-top10-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review agent application code against the OWASP Agentic AI Top 10 (not the LLM Top 10): tool misuse, memory poisoning, privilege, goal hijack, inter-agent trust.
- Maps findings to repo locations.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review this agent code against the OWASP Agentic AI Top 10."
- "Do any of my agent tools run without human approval?"
- "Is there an unbounded agent loop in this repo?"

You can also invoke it directly as `/agentic-top10-review:agentic-top10-review`. The step-by-step workflow Claude follows is in `skills/agentic-top10-review/SKILL.md`.

## Scope and limits

- Classic LLM application risks (prompt injection in a chatbot, output handling) with no tools or autonomy: review against the OWASP LLM Top...
- Designing the security model of an agent that does not exist yet: start with agent-threat-model; this review maps findings to existing code.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/agentic-top10-review/scripts/scan-lite.sh` - Lite POSIX scanner for SK009-R01 (tool without approval)...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install agentic-top10-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
