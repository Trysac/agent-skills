---
name: docs-link-check
description: "Check Markdown docs offline for broken relative links, case-sensitive path mismatches, missing heading anchors and links that escape the root. Claude reads the files and resolves the links; no network requests are made. Use when the user asks to check, audit or fix links in README or docs files."
---

# Docs link check

Offline check of the internal links of a Markdown documentation tree. Claude reads the Markdown files, lists the files that exist (Glob) and resolves each relative link against them. It makes no network requests and runs no project code.

## When to use

- The user asks whether the links in a README or a `docs/` folder still work.
- After moving, renaming or deleting files or headings in documentation.
- Before publishing docs, to catch links that work on a case-insensitive laptop but break on Linux.

## Procedure

1. Choose the documentation root (the repository root or a `docs/` folder). Links are resolved relative to each file; the root is the boundary.
2. List the Markdown files under the root (`**/*.md`, or the subset the user names) and list all files so existence and exact-case checks are possible.
3. For each Markdown file, extract the links as described in [references/rules.md](references/rules.md): inline links and images, reference definitions at line start, autolinks; ignore fenced code blocks and inline code spans.
4. Check each target:
   - `http://` / `https://`: do not fetch; list under "External URLs, not checked".
   - `mailto:`, `tel:`, `ftp:` and other schemes: ignore. Empty path: ignore.
   - `#fragment` only: must match a heading anchor of the same file (`missing_anchor`).
   - Relative path: percent-decode once, resolve against the file's folder, compare each path segment with exact case (`missing_file`); if the resolved path leaves the root through `..` report `outside_root`. If it points to a `.md` file and has a `#fragment`, check the anchor in that file; fragments on other file types are not checked.
5. Compute heading anchors with the GitHub-style slug rules in the rules reference (ATX headings only; duplicates get `-1`, `-2`).
6. Report problems grouped by file as `file:line:column: code target`. Suggest corrections (fix the case, update the moved path, use the current heading slug) and edit files only when the user asks.

## Codes

`missing_file`, `missing_anchor`, `outside_root`, `file_too_large` (skip files over about 5 MiB and say so). External URLs never count as problems.

## Scope and limits

Markdown files only. Setext headings and HTML anchors are not recognized, and generated sites may use different slugs. For very large trees, work folder by folder and state what was covered.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
