# Lint rules S000-S009

Rules follow the Agent Skills format: `name` 1-64 chars of a-z, 0-9 and inner `-`, equal to the
folder name; `description` 1-1024 chars; optional `license`, `compatibility` (max 500 chars),
`metadata` (one-level map) and `allowed-tools`. Rules checked 2026-11-05.

| Rule | Severity | Meaning | How to fix |
|---|---|---|---|
| S000 | error | SKILL.md is unreadable, a symlink, over 1 MiB or not valid UTF-8 | Make it a regular UTF-8 file under 1 MiB |
| S001 | error | Frontmatter fences missing, or syntax outside the supported subset | Start the file with `---`, close with `---`, use `key: value` pairs only |
| S002 | error | `name` or `description` missing or empty | Add the field |
| S003 | error | `name` breaks the format or differs from the folder name | Lowercase kebab-case, same as the folder |
| S004 | error | `description` over 1024 chars or `compatibility` over 500 | Shorten it |
| S005 | warning | `description` has no trigger cue (`use when`, `when the user`, `trigger`) | State when the skill applies, for example "Use when the user asks to ..." |
| S006 | warning | Body over 500 lines | Move detail into `references/` and link it |
| S007 | error | Relative link target does not exist | Fix the path or create the file |
| S008 | error | Relative link escapes the skill folder | Keep linked files inside the skill folder |
| S009 | error | XML tag in `name` or `description`, or `anthropic`/`claude` in `name` | Remove the tag or the reserved word |

## Supported frontmatter syntax

`key: value` scalars (plain, single-quoted, double-quoted), folded `>` and literal `|` blocks, and
one indented level of `key: value` pairs under `metadata`. Anything else (lists, flow maps,
anchors, duplicate keys) is reported as S001 with its line number.

## Link checking

Inline links and images only (`[text](path)`). Reference-style links are not checked. Links with a
scheme (`https:`), starting with `#` or `/`, are ignored. Fenced code blocks and inline code spans
are skipped. Query strings and fragments are stripped before the file check.

## Output format

One finding per line: `PATH:LINE: SEVERITY RULE MESSAGE`, sorted by path, line, rule. Errors are S000 to S004 and S007 to S009; warnings are S005 and S006. A skill passes when there are no errors; if the user wants strict mode, warnings fail too.

Trigger cues for S005 (case-insensitive, anywhere in the description): `use when`, `when the user`, `trigger`. Reserved words for S009: `anthropic`, `claude` (anywhere in `name`, case-insensitive). An XML tag is `<` followed by a letter or `/`, up to 200 characters, then `>`.
