# agent-ci-hardening

Review and harden CI workflows used by coding agents: GITHUB_TOKEN permissions, action pinning by commit SHA, pull_request_target risks and untrusted event data in run steps. Claude reads the workflow files and applies four written rules to GitHub Actions. Use when a workflow is about to be edited or run by a coding agent.

This plugin packages one Claude skill, `agent-ci-hardening`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Flags workflows with no permissions block or write-all (R01).
- Flags actions pinned by tag or branch instead of a full commit SHA (R02).
- Flags pull_request_target workflows that check out pull request code (R03, critical).
- Flags event data such as issue titles expanded inside run scripts (R04), and gives the fix pattern for each finding, plus a hardened workflow template.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review .github/workflows/ci.yml before the agent edits it."
- "Why is pull_request_target dangerous in this workflow?"
- "Pin all actions in my workflows and cut the token permissions."

You can also invoke it directly as `/agent-ci-hardening:agent-ci-hardening`. The step-by-step procedure Claude follows is in `skills/agent-ci-hardening/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install agent-ci-hardening
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
