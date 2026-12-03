---
name: skill-context-budget
description: "Estimate the per-turn token cost of installed skills, CLAUDE.md/AGENTS.md and MCP tool definitions from file sizes, then rank what to trim. Claude measures by listing and reading files. Use when context fills fast, before installing many skills, or when auditing context overhead."
---

# Skill Context Budget

Find out what your setup costs in tokens on every turn, then decide what to trim first. Claude estimates from file sizes and the frontmatter of each file; no program is run and the files are never edited without your confirmation.

## When to use

- "How many tokens do my skills cost per turn?"
- "My context fills very fast, what should I cut?"
- "Audit my CLAUDE.md and my MCP servers by cost."
- "I have too many skills installed."

## Always loaded vs on demand

| Cost type | What | Paid |
|---|---|---|
| Always loaded | skill `name` + `description`, CLAUDE.md / AGENTS.md, MCP tool definitions | every turn |
| On demand | SKILL.md body, `references/` files | only when the skill triggers |

Trim the always-loaded part first: it is paid on every turn whether or not it is used.

## Procedure

1. Locate the roots: `~/.claude/skills`, `.claude/skills`, `.agents/skills`, CLAUDE.md, AGENTS.md. Ask the user for any path you cannot see. If the user has MCP servers, ask them to save the `tools/list` result as JSON by hand (never connect to a server yourself).
2. Find every `SKILL.md`, `CLAUDE.md` and `AGENTS.md` under the roots (Glob; skip `.git` and `node_modules`) and get each file's size in bytes (a file listing, or `wc -c` if the user allows shell use).
3. Count with the rules in [references/rules.md](references/rules.md): tokens = ceil(bytes / 4). For a skill, always-loaded cost = bytes of the `name` and `description` frontmatter fields (including continuation lines); on-demand cost = the rest of the file (plus `references/*.md` if you want the full triggered cost). CLAUDE.md and AGENTS.md count in full as always loaded. If frontmatter cannot be read, count the whole file as on demand and ask the user to fix it.
4. Show a ranking, biggest first, one line per file: `tokens | always | on demand | kind | path`, then `TOTAL N tokens (always A, on demand D), F files`. Show the ten biggest consumers with their share of the total.
5. Apply the thresholds below (R01 to R05) and propose trims ordered by estimated saving per effort ([references/trim-playbook.md](references/trim-playbook.md)).
6. Ask for confirmation before touching any file. Never edit or delete automatically.
7. After the changes, measure again and report the before/after difference.

## Thresholds to flag

- R01 skill description over 250 characters.
- R02 SKILL.md body over about 5,000 tokens: move detail to `references/`.
- R03 CLAUDE.md / AGENTS.md over about 2,000 tokens (8 KB): keep rules, move long text out.
- R04 one MCP tool definition over about 500 tokens (name, description and compact input schema): shorten description, prune schema properties.
- R05 always-loaded total above a budget the user sets.

## Accuracy

Tokens are bytes divided by 4. The margin is about +-15% for English prose and up to +-30% for Spanish or code. Always state this margin in the report. This is not an exact count for any model.

## Limits

Does not count exact model tokens, does not connect to MCP servers, does not edit files on its own.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
