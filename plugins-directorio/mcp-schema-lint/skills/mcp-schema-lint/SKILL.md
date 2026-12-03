---
name: mcp-schema-lint
description: "Review a saved MCP tools/list JSON file for invalid tool names, weak descriptions, untyped input schema parameters and token bloat using ten written rules. Claude reads the file and reports findings with JSON pointers. Use when reviewing, auditing or fixing MCP tool definitions before release."
---

# mcp-schema-lint

Check MCP tool definitions against ten rules and fix what is reported. Claude reads a local JSON file only; it never connects to a server and runs no program.

## When to use

- The user asks to review, audit or clean up MCP tool definitions or a `tools/list` result.
- A server's tools are picked wrongly by agents, rejected by a client for their names, or cost too much context.
- Before publishing an MCP server.

## Procedure

1. Get the definitions as JSON: either `{ "tools": [...] }` (a `tools/list` result) or a bare array of tool objects. If the user only has source code, ask them to save the tool list to a file. Do not contact the server yourself.
2. Read the file and apply the ten rules below to every tool. Record each finding as `severity ruleId tool path message`; the path is an RFC 6901 JSON Pointer into the file.
3. Estimate tokens: `ceil(characters of the compact JSON / 4)` per tool and for the whole list.
4. Fix errors first, then warnings. Edit the definitions only if the user asks. Details: the references below.
5. Re-check until there are no errors. Report what changed: findings before and after, and the token estimate before and after.

## Rules

| Id | Default | Checks |
|---|---|---|
| `name-format` | error | Name is 1-128 characters of `A-Z a-z 0-9 _ - .` |
| `name-portability` | warning | Name also fits `^[a-zA-Z0-9_-]{1,64}$` (stricter model APIs) |
| `name-duplicate` | error | Names are unique within the list |
| `description-missing` | error | Every tool has a non-blank description (absent, not a string or blank is a finding) |
| `description-quality` | warning | Not shorter than 20 characters, not equal to the tool name (ignoring case), not a generic phrase (`does stuff`, `tool`, `helper`, `todo`, trailing `.` or `!` ignored) |
| `schema-root` | error | `inputSchema` is an object with `type: "object"` |
| `required-undefined` | error | Every `required` entry is a string declared in `properties` |
| `param-type-missing` | warning | Every parameter declares a type, enum, const, `$ref` or combinator |
| `param-description-missing` | warning | Every parameter has a description |
| `size-budget` | warning | Tool at most 800 tokens, whole list at most 8000 |

## Report format

Findings sorted by tool, then path, then rule. End with `N errors, M warnings` and the estimated tokens (total and per tool).

## References

- [references/tool-names.md](references/tool-names.md): name rules and how to rename.
- [references/input-schema.md](references/input-schema.md): input schema structure and `required`.
- [references/description-quality.md](references/description-quality.md): writing descriptions that agents can act on.
- [references/token-budget.md](references/token-budget.md): the estimate, the budgets and how to cut size.
- [references/rules.md](references/rules.md): every rule, conventions and limits.

## Limits

- `$ref` targets are not resolved and no full JSON Schema validation is done.
- The token figure is an approximation, not a tokenizer count. A clean report does not prove the server behaves correctly.
- Use it on definitions you are allowed to review; it only reads and reports.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
