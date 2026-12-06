# multitenant-saas-isolation-review

Review a Java multi-tenant SaaS for cross-tenant leaks in queries, caches, queues and file paths, reporting rule IDs with file and line. Use when checking a multi-tenant Java SaaS for data leaks between tenants.

This plugin packages one Claude skill, `multitenant-saas-isolation-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review a Java multi-tenant SaaS for cross-tenant leaks in queries, caches, queues and file paths, reporting rule IDs with file and line.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/multitenant-saas-isolation-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review the isolation between tenants" or "is there a leak between customers?"
- JPA repositories with `findAll`, or `@Query` without a tenant condition.
- `@Cacheable` with a key that has no tenant.

You can also invoke it directly as `/multitenant-saas-isolation-review:multitenant-saas-isolation-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install multitenant-saas-isolation-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
