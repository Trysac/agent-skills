# dotnet-framework-to-net8-migration

Plan a .NET Framework 4.x to .NET 8 migration project by project: dependency order, package compatibility, API blockers and test gates. Reads csproj, packages.config and sources. Use when planning a .NET Framework 4.x solution's move to .NET 8.

This plugin packages one Claude Code skill, `dotnet-framework-to-net8-migration`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Plan a .NET Framework 4.x to .NET 8 migration project by project: dependency order, package compatibility, API blockers and test gates.
- Reads csproj, packages.config and sources.
- Best used when planning a .NET Framework 4.x solution's move to .NET 8.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Plan the .NET Framework 4.x to .NET 8 migration project by project."
- "Which projects should I migrate first?"
- "Find System.Web and WCF blockers."

You can also invoke it directly as `/dotnet-framework-to-net8-migration:dotnet-framework-to-net8-migration`. The step-by-step workflow Claude follows is in `skills/dotnet-framework-to-net8-migration/SKILL.md`.

## Scope and limits

- Code already on modern .NET: use dotnet-modern.
- EF6 to EF Core migration files after the port: use ef-core-migrations-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/dotnet-framework-to-net8-migration/scripts/order-projects.sh` - Prints the leaf-to-root order of the .csproj files below a...
- `skills/dotnet-framework-to-net8-migration/scripts/scan-blockers.sh` - Reports SK085-R01 (System.Web, Global.asax), SK085-R02 (WCF...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install dotnet-framework-to-net8-migration@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
