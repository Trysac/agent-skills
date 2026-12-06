# helm-chart-review

Review Helm charts from files or rendered output: values design, template hygiene, resource limits, security context, probes, image tags. Offline; no cluster access. Use when reviewing a Helm chart or its rendered templates.

This plugin packages one Claude Code skill, `helm-chart-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review Helm charts from files or rendered output: values design, template hygiene, resource limits, security context, probes, image tags.
- Offline; no cluster access.
- Best used when reviewing a Helm chart or its rendered templates.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review this Helm chart for image tags and values design."
- "Which template values are missing from values.yaml?"
- "Check resource limits and probes in the rendered output."

You can also invoke it directly as `/helm-chart-review:helm-chart-review`. The step-by-step workflow Claude follows is in `skills/helm-chart-review/SKILL.md`.

## Scope and limits

- Plain rendered manifests with no chart: use k8s-manifest-review.
- Secrets in values files: use iac-secrets-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/helm-chart-review/scripts/check-image-tags.sh` - SK083-R02: image tag is latest or empty.
- `skills/helm-chart-review/scripts/check-values-refs.sh` - SK083-R05: .Values.x used in a template but missing from...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install helm-chart-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
