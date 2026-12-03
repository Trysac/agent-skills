# zero-downtime-migrations

Review SQL migration files (Flyway, Liquibase, goose, sqlx) for blocking operations and plan expand/contract changes with no downtime. Claude reads the files; it never touches a live database. Use when reviewing a migration or changing a schema under live traffic.

This plugin packages one Claude skill, `zero-downtime-migrations`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Flags blocking and destructive statements: index creation without CONCURRENTLY, NOT NULL columns without a default, column type changes, renames and drops.
- Classifies each statement as safe, blocking, breaking or destructive.
- Rewrites blocking changes as expand, backfill and contract steps with a deploy order and a rollback for each step.
- Covers Flyway, Liquibase, goose and sqlx file layouts; works on files only.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review V2__add_status.sql for zero-downtime safety."
- "How do I add a NOT NULL column to a big table without downtime?"
- "Plan an expand and contract change to rename a column."

You can also invoke it directly as `/zero-downtime-migrations:zero-downtime-migrations`. The step-by-step procedure Claude follows is in `skills/zero-downtime-migrations/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install zero-downtime-migrations
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
