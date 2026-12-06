# gitlab-azure-pipelines-optimizer

Optimize GitLab CI and Azure Pipelines YAML: add caching, parallel jobs, rules and path filters, interruptible runs and shallow clones. Use when a GitLab CI or Azure Pipelines run is slow or uses too many CI minutes.

This plugin packages one Claude skill, `gitlab-azure-pipelines-optimizer`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Optimize GitLab CI and Azure Pipelines YAML: add caching, parallel jobs, rules and path filters, interruptible runs and shallow clones.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/gitlab-azure-pipelines-optimizer/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Speed up my pipeline" or "CI minutes are too high."
- A pipeline reinstalls dependencies on every run.
- `.gitlab-ci.yml` or `azure-pipelines.yml` is present and runs are slow.

You can also invoke it directly as `/gitlab-azure-pipelines-optimizer:gitlab-azure-pipelines-optimizer`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install gitlab-azure-pipelines-optimizer
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
