# nist-ai-rmf-control-map

Map an AI project to NIST AI RMF functions (Govern, Map, Measure, Manage) with controls and repo evidence, and list gaps. Not legal advice; framework data carries a verification date. Use when mapping a project to the NIST AI RMF or answering a customer's AI questionnaire.

This plugin packages one Claude Code skill, `nist-ai-rmf-control-map`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Map an AI project to NIST AI RMF functions (Govern, Map, Measure, Manage) with controls and repo evidence, and list gaps.
- Not legal advice; framework data carries a verification date.
- Best used when mapping a project to the NIST AI RMF or answering a customer's AI questionnaire.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Map this project to NIST AI RMF functions."
- "Answer this customer AI questionnaire from repo evidence."
- "List the Govern and Measure gaps."

You can also invoke it directly as `/nist-ai-rmf-control-map:nist-ai-rmf-control-map`. The step-by-step workflow Claude follows is in `skills/nist-ai-rmf-control-map/SKILL.md`.

## Scope and limits

- Legal compliance determinations: the map is not legal advice.
- EU AI Act obligations: use eu-ai-act-classification-dossier.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/nist-ai-rmf-control-map/scripts/gaps.sh` - gaps.sh - list SK057 gaps (R01-R06) in an ai-project.yaml.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install nist-ai-rmf-control-map@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
