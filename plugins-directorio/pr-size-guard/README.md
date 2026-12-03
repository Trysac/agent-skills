# pr-size-guard

Measure pull request size from git numstat or a diff, skipping lock and generated files, and plan how to split big changes into reviewable slices. Claude counts the lines by reading the numstat or diff you provide.

This plugin packages one Claude skill, `pr-size-guard`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Counts reviewable lines (added plus deleted, binary files and generated or lock files excluded).
- Classifies the change as ok, warn or fail against thresholds (defaults 400 and 1000 lines, adjustable).
- Proposes directory-based slices that each fit under a line limit, flagging oversized groups.
- Gives a principled order for turning slices into a stack of small pull requests.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Is this PR too big? Here is the git diff --numstat output."
- "Split this branch into reviewable pull requests."
- "State the honest size of my change for the PR description."

You can also invoke it directly as `/pr-size-guard:pr-size-guard`. The step-by-step procedure Claude follows is in `skills/pr-size-guard/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install pr-size-guard
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
