# skill-trigger-writer

Write and test skill descriptions that actually trigger: draft the frontmatter description, build positive and negative activation cases, and score them. Use when a skill is not invoked or before publishing.

This plugin packages one Claude Code skill, `skill-trigger-writer`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Drafts a skill frontmatter description that triggers reliably.
- Builds positive and negative activation cases.
- Scores the cases with a check script and checks the description length limit.
- Includes the description formula and the cases file format.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Write a better description for my skill."
- "My skill is not being invoked, why?"
- "Build trigger test cases for my skill."

You can also invoke it directly as `/skill-trigger-writer:skill-trigger-writer`. The step-by-step workflow Claude follows is in `skills/skill-trigger-writer/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/skill-trigger-writer/scripts/check.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the skill folder and optional cases file you name. They do not search outside the paths you give them.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install skill-trigger-writer@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
