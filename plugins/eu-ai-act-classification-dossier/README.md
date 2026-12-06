# eu-ai-act-classification-dossier

Classify an AI system under the EU AI Act (role, Annex III area, transparency duties) and build an evidence dossier of obligations and gaps. Not legal advice; rules file carries its verification date. Use when asking whether an AI system is high-risk under the EU AI Act or preparing its evidence dossier.

This plugin packages one Claude Code skill, `eu-ai-act-classification-dossier`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Classify an AI system under the EU AI Act (role, Annex III area, transparency duties) and build an evidence dossier of obligations and gaps.
- Not legal advice; rules file carries its verification date.
- Best used when asking whether an AI system is high-risk under the EU AI Act or preparing its evidence dossier.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Is my AI system high-risk under the EU AI Act?"
- "Build an evidence dossier of obligations and gaps."
- "Which transparency duties apply to my chatbot?"

You can also invoke it directly as `/eu-ai-act-classification-dossier:eu-ai-act-classification-dossier`. The step-by-step workflow Claude follows is in `skills/eu-ai-act-classification-dossier/SKILL.md`.

## Scope and limits

- A legal opinion or a final classification decision: the output is evidence for counsel, not legal advice.
- Personal data processing that needs a DPIA: use dpia-privacy-by-design.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/eu-ai-act-classification-dossier/scripts/classify.sh` - Lite checks for SK051-R01, R02, R03 and R06 on a...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install eu-ai-act-classification-dossier@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
