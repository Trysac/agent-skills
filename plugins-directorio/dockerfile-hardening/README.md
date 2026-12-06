# dockerfile-hardening

Harden and slim Dockerfiles for Go, Rust, JVM and .NET: multi-stage builds, minimal base, non-root user, pinned versions and layer cache order, with a rewrite and explanations. Use when reviewing or improving a Dockerfile.

This plugin packages one Claude skill, `dockerfile-hardening`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Harden and slim Dockerfiles for Go, Rust, JVM and .NET: multi-stage builds, minimal base, non-root user, pinned versions and layer cache order, with a rewrite and explanations.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/dockerfile-hardening/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Make this Dockerfile multi-stage."
- "The container image is too large."
- "This container runs as root, fix it."

You can also invoke it directly as `/dockerfile-hardening:dockerfile-hardening`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install dockerfile-hardening
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
