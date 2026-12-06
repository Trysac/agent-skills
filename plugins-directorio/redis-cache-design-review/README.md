# redis-cache-design-review

Review source code that uses Redis as a cache: key naming, missing TTLs, invalidation on writes, stampede risk and unbounded keys. Use when adding Redis caching or chasing stale cached data.

This plugin packages one Claude skill, `redis-cache-design-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review source code that uses Redis as a cache: key naming, missing TTLs, invalidation on writes, stampede risk and unbounded keys.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/redis-cache-design-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review the Redis caching in this code" (SET, GET, DEL on a Redis client).
- "Add caching here."
- "Stale data after an update" or "cache stampede."

You can also invoke it directly as `/redis-cache-design-review:redis-cache-design-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install redis-cache-design-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
