---
name: mcp-tool-design
description: "Review and design the tool surface of an MCP server: verb_object names, descriptions that say when to use the tool, paginated listing tools, tool count, consolidation by intent and error messages an agent can recover from. Claude reads a saved tools/list JSON and applies written rules. Use when an MCP server has too many tools or agents pick the wrong one."
---

# MCP Tool Design

An agent chooses tools from their names and descriptions and pays tokens for every definition on every turn. A server with many overlapping tools is expensive and gets misused. Design the surface around what the user wants done, not around the API endpoints. Claude applies the rules by reading a saved tool list; it never connects to a server.

## When to use

- "Review the tools of my MCP server."
- "I have 40 tools and the agent picks the wrong one."
- "How should I name and describe this tool?"
- "Write error messages an agent can recover from."

## Procedure

1. Get the tool list: ask the user to save the server's `tools/list` result as JSON (an array of tools or `{"tools": [...]}`).
2. Read it and check names (R02), descriptions (R03), listing tools without limit or cursor (R04) and the tool count (R06), using the exact tests in [references/rules.md](references/rules.md).
3. Fix each finding at the field it cites. Rules and fixes are in the same reference.
4. If there are more than 20 tools, group CRUD tools on the same object into one intent-level tool with an `action` enum. Never drop a capability: every old tool must map to an action value.
5. Rewrite error messages as what failed, why, and what to try next ([references/error-messages.md](references/error-messages.md)).
6. Re-check until no findings remain.

## Report format

`SK022-R02 get_data [name]: name is too generic; name the intent and the object`, one line per finding; or `No findings (N tools)`. Rule ids: R02 name, R03 description, R04 listing without limit or cursor, R06 tool count (R01 consolidation, R05 error examples and R07 parameter naming are judgment checks described in the rules reference).

## Rules of thumb

- Name as `verb_object`: `search_orders`, not `orders` or `get_data`.
- Description says what it does, `Use when ...`, and what it is not for.
- Every listing tool takes `limit` and a cursor.
- Parameters with a fixed set of values use `enum`.
- Do not repeat the object in parameter names (`id`, not `order_id`, inside `get_order`).

## Limits

Line-level checks on names and descriptions are heuristics and can flag acceptable choices. Token counts are approximate (characters divided by 4).

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
