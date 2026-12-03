# secrets-precommit

Review files for leaked secrets (cloud, GitHub, Slack, Stripe, Google, AI keys, private keys, high-entropy assignments) using ten written patterns, reporting only a redacted prefix, never the secret. Claude searches the files you point to.

This plugin packages one Claude skill, `secrets-precommit`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Searches files for ten kinds of secrets, using patterns written so only a short prefix of a match appears in the output.
- Reports the rule, file, line and column of each hit with a redacted value.
- Explains what to do with a real secret: remove it, load it from a secret store and rotate it.
- Supports team-specific patterns and allowlists that you state.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Check my staged files for secrets before I commit."
- "Search this repo for leaked API keys, without printing them."
- "Is this value in config.py a real credential or a placeholder?"

You can also invoke it directly as `/secrets-precommit:secrets-precommit`. The step-by-step procedure Claude follows is in `skills/secrets-precommit/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install secrets-precommit
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
