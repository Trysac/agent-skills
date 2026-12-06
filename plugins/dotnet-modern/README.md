# dotnet-modern

Review and modernize C#/.NET 8-10 services: minimal APIs, async/await, DI lifetimes, options pattern, EF Core migrations and N+1 queries. Use on .cs, csproj and EF migrations.

This plugin packages one Claude Code skill, `dotnet-modern`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review and modernize C#/.NET 8-10 services: minimal APIs, async/await, DI lifetimes, options pattern, EF Core migrations and N+1 queries.
- Best used when on .cs, csproj and EF migrations.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Modernize this .NET 8 service: minimal APIs, DI lifetimes, options."
- "Find N+1 queries in these EF Core calls."
- "Review async/await usage in this C# project."

You can also invoke it directly as `/dotnet-modern:dotnet-modern`. The step-by-step workflow Claude follows is in `skills/dotnet-modern/SKILL.md`.

## Scope and limits

- Porting .NET Framework 4.x applications: use dotnet-framework-to-net8-migration.
- EF Core migration files in depth (data loss, rollback): use ef-core-migrations-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/dotnet-modern/scripts/scan-lite.awk` - POSIX awk rules SK038-R01..SK038-R03 for dotnet-modern Lite
- `skills/dotnet-modern/scripts/scan-lite.sh` - POSIX Lite scanner for dotnet-modern (rules SK038-R01 to...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install dotnet-modern@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
