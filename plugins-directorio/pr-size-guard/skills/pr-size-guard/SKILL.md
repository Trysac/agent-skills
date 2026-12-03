---
name: pr-size-guard
description: "Measure pull request size from git numstat or a diff, skipping lock and generated files, and plan how to split big changes into reviewable slices. Claude counts the lines by reading the numstat or diff you provide. Use when the user asks if a PR is too big, wants a size check, or asks to split a PR."
---

# pr-size-guard

Counts reviewable lines (added plus deleted, non-binary, not on the ignore list), classifies the change as `ok`, `warn` or `fail`, and proposes directory-based slices that each fit under a line limit. Claude does the counting by reading the numstat or diff the user provides; no program is run.

## When to use

- The user asks "is this PR too big?", wants a size gate, or a reviewable-size target.
- A branch has grown and needs to be split before review.
- You are about to open a PR and want to state its size honestly.

## Procedure

1. Get the input: the output of `git diff --numstat origin/main...HEAD` (exact and fastest) or a unified diff saved to a file. Use the same base the PR will use. Ask the user to produce it, or run the git command only if the user allows it.
2. Count per [references/measuring.md](references/measuring.md): lines = added + deleted per file; binary files count 0; renames count at the new path; skip files on the ignore list (lock files, `*.min.js`, `*.snap`, `vendor/**`, `dist/**`, `node_modules/**`, `__snapshots__/**` by default).
3. Report the status line, for example `status: warn (512 lines counted, 2000 ignored)`. Defaults: `ok` up to 400 counted lines, `warn` up to 1000, `fail` above. Use the team's thresholds if the user gives them.
4. If it is `warn` or `fail`, build the slices (group by first directory segment, pack first-fit under the limit, default 400 lines; `oversized` when one group alone exceeds the limit; regroup at depth 2) and read [references/splitting.md](references/splitting.md) to turn them into a sequence of smaller PRs.
5. Re-measure after splitting each part.

## Reporting

State the counted lines, ignored lines, status and thresholds used, and whether a split is recommended. Say which files were ignored by pattern so the number is not mistaken for the full diff size. List slices as `slice N: dirs (lines[, oversized])`.

## Limits

Directory grouping does not know about code dependencies; check that each part builds and passes tests on its own. Very large diffs should be counted file by file from the numstat.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
