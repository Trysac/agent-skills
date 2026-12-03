---
name: skill-linter
description: "Review agent skill folders (SKILL.md) for frontmatter, name, description limits, trigger cues, body length and broken links using ten written rules (S000-S009). Claude reads the skill files and reports findings by file, line and rule. Use when the user asks to validate, review or fix a SKILL.md before committing or publishing."
---

# Skill linter

Checks a skill folder against the Agent Skills format with rules S000-S009 and reports findings with file, line, rule id and severity. Claude reads the files and applies the rules; no program is run and files are changed only if the user asks.

## Procedure

1. Find the target: a skill folder, a folder tree with several skills, or a `SKILL.md` file (Glob `**/SKILL.md`).
2. For each skill, read `SKILL.md` and its folder listing and apply the rules in [references/rules.md](references/rules.md): frontmatter first (S000 to S004, S009), then description cue (S005), body length (S006), then every relative link (S007, S008).
3. Report findings as `PATH:LINE: SEVERITY RULE MESSAGE`, sorted by path, line, rule.
4. For each rule id, propose the fix from the reference. Fix errors first, then warnings. Keep the meaning of the description; only add the missing trigger cue or shorten it.
5. After the user agrees and edits are made, read the files again until there are no errors; report what changed and which findings remain.

## Rules at a glance

S000 unreadable file (not a regular UTF-8 file, over 1 MiB, or a symlink); S001 frontmatter fences or syntax; S002 missing name or description; S003 name format (1-64 chars of a-z, 0-9 and inner `-`) or folder mismatch; S004 description over 1024 chars or compatibility over 500; S005 no trigger cue (warning); S006 body over 500 lines (warning); S007 missing link target; S008 link escapes the skill folder; S009 XML tag in name or description, or reserved word in name.

## Limits

- The frontmatter subset: `key: value` scalars, quoted strings, `>` and `|` blocks and one level under `metadata`; other syntax (lists, flow maps, anchors, duplicate keys) is reported as S001. A strict YAML parser may accept more than this.
- Only inline Markdown links are checked, not reference-style links; links with a scheme, starting with `#` or `/`, are ignored; fenced code blocks and inline code are skipped; query strings and fragments are stripped before checking a file.
- Rules checked against the Agent Skills format on 2026-11-05.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
