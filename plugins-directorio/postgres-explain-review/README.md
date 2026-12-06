# postgres-explain-review

Review PostgreSQL SQL and exported EXPLAIN (ANALYZE, JSON or text) plans: seq scans, bad row estimates, missing indexes, sorts and join choices. Use when a PostgreSQL query is slow or a plan needs interpretation.

This plugin packages one Claude skill, `postgres-explain-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review PostgreSQL SQL and exported EXPLAIN (ANALYZE, JSON or text) plans: seq scans, bad row estimates, missing indexes, sorts and join choices.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/postgres-explain-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Why is this PostgreSQL query slow?" with an EXPLAIN plan or `.sql` file.
- Plans showing `Seq Scan`, `Rows Removed by Filter`, `Nested Loop` or `Sort Method: external`.
- "Recommend indexes for this slow query."

You can also invoke it directly as `/postgres-explain-review:postgres-explain-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install postgres-explain-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
