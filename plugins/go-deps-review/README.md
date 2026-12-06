# go-deps-review

Review Go dependencies offline from go.mod and go.sum: replace directives, vanity imports, pseudo-versions, retracted or deprecated modules, licenses. Produces a risk report; govulncheck is suggested, not run.

This plugin packages one Claude Code skill, `go-deps-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review Go dependencies offline from go.mod and go.sum: replace directives, vanity imports, pseudo-versions, retracted or deprecated modules, licenses.
- Produces a risk report; govulncheck is suggested, not run.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review the go.mod and go.sum of this repo for risky dependencies."
- "Do any replace directives or pseudo-versions in go.mod worry you?"
- "Which of my Go modules are retracted or deprecated?"

You can also invoke it directly as `/go-deps-review:go-deps-review`. The step-by-step workflow Claude follows is in `skills/go-deps-review/SKILL.md`.

## Scope and limits

- Known CVEs in Go modules: this review only suggests govulncheck; run `govulncheck ./...` yourself for vulnerability data.
- Maven, Gradle or NuGet manifests: use jvm-dotnet-deps-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/go-deps-review/scripts/review.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install go-deps-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
