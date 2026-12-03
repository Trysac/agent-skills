# agent-sandbox-policy

Design and review a sandbox policy.yaml for a coding agent: classify risk (read-only analysis or workspace edits), start from a baseline template, restrict paths, commands and network, and check the file against three written rules. Claude validates the policy by reading it.

This plugin packages one Claude skill, `agent-sandbox-policy`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Classifies the agent task as Tier 1 (read-only analysis) or Tier 2 (workspace edits) with a short questionnaire.
- Drafts a policy.yaml from a baseline template and tailors paths, commands and network.
- Checks the policy for root or home paths allowed (R01), missing credential denies (R02) and relative command names (R03).
- Recommends an isolation boundary for the tier.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "What sandbox do I need for this agent?"
- "Validate my policy.yaml."
- "Design the paths, commands and network policy for an agent that edits my repo unsupervised."

You can also invoke it directly as `/agent-sandbox-policy:agent-sandbox-policy`. The step-by-step procedure Claude follows is in `skills/agent-sandbox-policy/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install agent-sandbox-policy
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
