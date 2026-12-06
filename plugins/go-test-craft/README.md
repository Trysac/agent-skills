# go-test-craft

Generate and review idiomatic Go tests: table-driven subtests, t.Helper, t.Parallel, fuzz targets and -race checks. Use when writing, reviewing or fixing *_test.go files, or when Go tests are flaky.

This plugin packages one Claude Code skill, `go-test-craft`, with its reference notes and bundled helper scripts. It is a "lite" edition: the checks it performs are the ones listed below and in the skill's `references/` folder, nothing more. Version 0.1.2, by José Miguel Gómez.

## What it does

- Writes and reviews idiomatic Go tests: table-driven subtests, t.Helper and t.Parallel.
- Adds fuzz targets for parsers and guides running tests with -race.
- Includes a scan script that reports test-quality findings in *_test.go files.
- Provides references for table-driven tests, fuzzing and the race detector.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Write table-driven tests for this Go function."
- "Fuzz this parser."
- "This Go test is flaky, run it with -race and fix it."

You can also invoke it directly as `/go-test-craft:go-test-craft`. The step-by-step workflow Claude follows is in `skills/go-test-craft/SKILL.md`.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/go-test-craft/scripts/scan.awk`
- `skills/go-test-craft/scripts/scan.sh`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.


**Files read.** The scripts read only the Go files or directories you name. They do not search outside the paths you give them.

**Files written.** It never modifies or creates files in your project. It uses a temporary file or directory created with `mktemp` for intermediate output and removes it on exit; results are printed to standard output.

**Network.** No network access: the scripts contain no network calls and import no networking module.

**Environment variables.** The scripts do not read environment variables or the process environment.

**Execution of scanned content.** Files you point the skill at are parsed or searched as text; their contents are never imported or executed.

Claude itself may also read files you point it at, using its normal tools and your normal permission prompts. This plugin does not add hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install go-test-craft@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
