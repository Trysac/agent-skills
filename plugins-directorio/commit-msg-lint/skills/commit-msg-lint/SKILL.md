---
name: commit-msg-lint
description: "Check and fix commit messages against Conventional Commits 1.0.0 with ten rules (C001-C010) and safe correction suggestions. Claude checks the message by reading it. Use when the user asks to write, review or validate a commit message, or to define commit message conventions."
---

# commit-msg-lint

Validate a commit message against Conventional Commits 1.0.0 and give a corrected version when a safe fix exists. Claude applies the rules by reading the message (pasted text or a file such as `.git/COMMIT_EDITMSG`); nothing is executed and nothing is rewritten unless the user asks.

## When to use

- Before running `git commit`, to check the message you are about to write.
- When reviewing commits that "do not look right" (wrong type, trailing period, missing blank line).
- When the user wants a project convention for types and scopes.

## Procedure

1. Get the message (pasted text, or read the file the user names).
2. Clean it exactly as described in [references/rules.md](references/rules.md): convert CRLF to LF, drop everything from a git scissors line (`# ---- >8 ----`) onward, drop lines starting with `#`, strip trailing blank lines. Skip headers starting with `Merge `, `Revert "`, `fixup!` or `squash!` (no findings) unless the user wants them checked.
3. Apply the ten rules below, using the grammar and examples in the reference. Note the conventions the user gave: allowed types (default: feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert), allowed scopes, whether a scope is required, maximum header length (default 72 characters).
4. Print findings as `C00x name: message (line N)`, sorted by line then rule id. If clean, say so.
5. Offer a corrected message when a safe fix exists (see below) and re-check it mentally against all rules before showing it.
6. For anything that needs judgement (unknown type, long header, wrong scope) tell the author what to change rather than choosing for them.
7. Write the corrected message to a file only if the user asks.

## Rules at a glance

| Id | Meaning |
|---|---|
| C001 | Header is not `type(scope)!: description`. When this fires, evaluate only C001 and C007. |
| C002 | Type not in the allowed list |
| C003 | Type is not lowercase |
| C004 | Header longer than the maximum (default 72 characters) |
| C005 | Description ends with a period |
| C006 | Empty scope `()` |
| C007 | No blank line after the header |
| C008 | Breaking-change footer misspelt (must be `BREAKING CHANGE` or `BREAKING-CHANGE`) |
| C009 | Scope not in the allowed scopes (only when scopes are configured) |
| C010 | Scope required but missing (only when the project requires one) |

Details, grammar and examples: [references/rules.md](references/rules.md).

## Safe suggestions

Apply only these, in order, and only if the result passes every rule: map an alias to its type (`feature` to `feat`, `bugfix` or `fixes` to `fix`, `doc` to `docs`, `tests` to `test`) and lowercase the type; add a missing space after the colon; remove one trailing period; insert a blank line after the header. Build the suggestion from the cleaned message, so git comment lines are not carried into it. Otherwise make no suggestion.

## Limits

Only the header, footers and blank-line structure are checked; the quality of the description and body is a human judgement. Input over about 64 KiB is not reviewed.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
