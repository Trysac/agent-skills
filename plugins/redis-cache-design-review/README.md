# redis-cache-design-review

Review source code that uses Redis as a cache: key naming, missing TTLs, invalidation on writes, stampede risk, unbounded keys. Static, offline; no Redis connection. Use when adding Redis caching or chasing stale cached data.

This plugin packages one Claude Code skill, `redis-cache-design-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review source code that uses Redis as a cache: key naming, missing TTLs, invalidation on writes, stampede risk, unbounded keys.
- Static, offline; no Redis connection.
- Best used when adding Redis caching or chasing stale cached data.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review how this code uses Redis as a cache."
- "Which keys have no TTL?"
- "Is there a cache stampede risk here?"

You can also invoke it directly as `/redis-cache-design-review:redis-cache-design-review`. The step-by-step workflow Claude follows is in `skills/redis-cache-design-review/SKILL.md`.

## Scope and limits

- Redis server operations (memory policy, persistence, cluster sizing): the review reads application code and never connects.
- Redis used as a queue or primary datastore: the rules target cache usage.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/redis-cache-design-review/scripts/review.sh` - Lite review: runs rules.awk (R01, R02, R06) over a source...
- `skills/redis-cache-design-review/scripts/rules.awk` - Lite checks: R01 (SET without TTL), R02 (key without...

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install redis-cache-design-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
