# dotnet-framework-to-net8-migration

Plan a .NET Framework 4.x to .NET 8 migration project by project: dependency order, package compatibility, API blockers and test gates, from csproj, packages.config and sources. Use when planning a .NET Framework 4.x solution's move to .NET 8.

This plugin packages one Claude skill, `dotnet-framework-to-net8-migration`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Plan a .NET Framework 4.x to .NET 8 migration project by project: dependency order, package compatibility, API blockers and test gates, from csproj, packages.config and sources.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/dotnet-framework-to-net8-migration/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Migrate this solution to .NET 8."
- "Which project do I migrate first?"
- Projects with `<TargetFrameworkVersion>v4.`, a `packages.config`, `System.Web`, `Global.asax`, `ServiceModel` or `app.config`.

You can also invoke it directly as `/dotnet-framework-to-net8-migration:dotnet-framework-to-net8-migration`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install dotnet-framework-to-net8-migration
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
