# ai-bom-system-card

Inventory models, datasets, providers and limits of an AI system from repo files and write an auditable AI-BOM and system card. Reads files only; never reads environment variables or secrets. Use when listing the models and providers a project uses or drafting its system card.

This plugin packages one Claude Code skill, `ai-bom-system-card`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Inventory models, datasets, providers and limits of an AI system from repo files and write an auditable AI-BOM and system card.
- Reads files only; never reads environment variables or secrets.
- Best used when listing the models and providers a project uses or drafting its system card.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Inventory the models and providers this repo uses."
- "Write an AI-BOM and system card for this project."
- "Which models are unversioned?"

You can also invoke it directly as `/ai-bom-system-card:ai-bom-system-card`. The step-by-step workflow Claude follows is in `skills/ai-bom-system-card/SKILL.md`.

## Scope and limits

- Models or providers configured only through environment variables or a secrets store: the scan never reads those, so list them by hand.
- Software dependency inventories (SBOM) for non-AI packages: use an SBOM generator such as Syft.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/ai-bom-system-card/scripts/scan.sh` - Lite scan: unversioned models (R01), datasets (R03) and...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install ai-bom-system-card@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
