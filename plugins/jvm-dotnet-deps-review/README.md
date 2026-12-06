# jvm-dotnet-deps-review

Review Maven, Gradle and NuGet dependency files offline: floating versions, untrusted or HTTP repositories, typosquatting-like names, missing checksums, license hints. Produces a risk report.

This plugin packages one Claude Code skill, `jvm-dotnet-deps-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review Maven, Gradle and NuGet dependency files offline: floating versions, untrusted or HTTP repositories, typosquatting-like names, missing checksums, license hints.
- Produces a risk report.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review this pom.xml for floating versions and HTTP repositories."
- "Check my build.gradle dependencies for supply-chain risk."
- "Are there suspicious package names in this .csproj?"

You can also invoke it directly as `/jvm-dotnet-deps-review:jvm-dotnet-deps-review`. The step-by-step workflow Claude follows is in `skills/jvm-dotnet-deps-review/SKILL.md`.

## Scope and limits

- Go modules: use go-deps-review, which reads go.mod and go.sum.
- Known vulnerabilities in resolved versions: the review is offline and has no CVE data;

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/jvm-dotnet-deps-review/scripts/review-lite.awk`
- `skills/jvm-dotnet-deps-review/scripts/review-lite.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install jvm-dotnet-deps-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
