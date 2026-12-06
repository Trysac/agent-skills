# multitenant-saas-isolation-review

Review a Java multi-tenant SaaS for cross-tenant leaks in queries, caches, queues and file paths. Reads Java sources and SQL; reports rule IDs with file and line. Use when checking a multi-tenant Java SaaS for data leaks between tenants.

This plugin packages one Claude Code skill, `multitenant-saas-isolation-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review a Java multi-tenant SaaS for cross-tenant leaks in queries, caches, queues and file paths.
- Reads Java sources and SQL; reports rule IDs with file and line.
- Best used when checking a multi-tenant Java SaaS for data leaks between tenants.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Find queries missing a tenant condition."
- "Do my cache keys include the tenant?"
- "Review queues and file paths for cross-tenant leaks."

You can also invoke it directly as `/multitenant-saas-isolation-review:multitenant-saas-isolation-review`. The step-by-step workflow Claude follows is in `skills/multitenant-saas-isolation-review/SKILL.md`.

## Scope and limits

- Non-Java services: the scan reads Java sources and SQL.
- OAuth and token validation: use oauth-oidc-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/multitenant-saas-isolation-review/scripts/r01-queries.sh`
- `skills/multitenant-saas-isolation-review/scripts/r01.awk`
- `skills/multitenant-saas-isolation-review/scripts/r03-cache-keys.sh`
- `skills/multitenant-saas-isolation-review/scripts/r03.awk`

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install multitenant-saas-isolation-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
