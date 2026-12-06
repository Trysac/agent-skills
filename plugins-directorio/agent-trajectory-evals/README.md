# agent-trajectory-evals

Evaluate agent trajectories from exported transcripts: tool-call sequence, redundant steps, loops and policy violations, with a report and a rubric for the final outcome. Use when judging how an agent reached its result, not only the result.

This plugin packages one Claude skill, `agent-trajectory-evals`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Evaluate agent trajectories from exported transcripts: tool-call sequence, redundant steps, loops and policy violations, with a report and a rubric for the final outcome.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/agent-trajectory-evals/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review the trajectory of this agent."
- "Were there loops or redundant steps in this execution?"
- "Check that the agent did not use forbidden tools."

You can also invoke it directly as `/agent-trajectory-evals:agent-trajectory-evals`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install agent-trajectory-evals
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
