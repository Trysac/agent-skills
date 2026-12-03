---
name: diff-coverage
description: "Measure test coverage of only the lines a change adds, by reading a unified diff together with a Cobertura XML or coverage.py JSON report and joining them by file and line number. Claude does the join by reading both files. Use when asked for diff coverage, patch coverage, or whether the new lines of a PR are tested."
license: MIT
---

# diff-coverage

Answer "are the lines this change adds actually tested?" Whole-project coverage hides a poorly tested patch; this skill measures only the added lines. Claude reads the two files and does the join itself; nothing is executed, and git is never run by the skill.

## When to use

- A user asks for diff coverage or patch coverage of a branch or pull request.
- A review needs to know which new lines have no test.
- CI should fail when less than N percent of the changed lines are covered (Claude can compute the figure and the pass/fail against a threshold the user states).

## Inputs the user provides

- A unified diff of the change (for example saved from `git diff origin/main...HEAD`).
- A coverage report from the test run: Cobertura XML (`coverage.xml`) or coverage.py JSON (`coverage.json`). The format is recognized from the first character: `<` is Cobertura XML, `{` is coverage.py JSON.

Claude does not produce these files; ask the user to generate them with their own tools if missing.

## Procedure

1. Read the diff. For each file whose new path is not `/dev/null`, collect the added lines (`+` lines) with their new-side line numbers, computed from each hunk header `@@ -a,b +c,d @@` (new-side numbering starts at `c`; context lines and `+` lines advance it, `-` lines do not). Strip `a/` and `b/` prefixes; ignore `\ No newline at end of file`; tolerate CRLF.
2. Read the coverage report as described in [references/how-it-works.md](references/how-it-works.md): for Cobertura, every `class` element's `filename` with its `lines/line` entries (`number`, `hits`); for coverage.py JSON, `files.<path>.executed_lines` (covered) and `missing_lines` (not covered). Refuse XML that contains `<!DOCTYPE` or `<!ENTITY`.
3. Match each diff path to a coverage path (equal, or one ends with `/` plus the other; the longest match wins). A diff path with no match is `unmeasured` and does not count toward the percentage.
4. For each matched file, count an added line as executable only if the report has an entry for it; it is covered when hits are above zero (any class entry with hits above zero counts) or it is in `executed_lines`. Comments, blank lines and untracked signatures are skipped, not counted as missing.
5. Compute `percent = covered * 100 / executable` over all changed lines, rounded half up to one decimal. With no executable changed lines the result is "no executable changed lines" and it passes. Against a user threshold, pass when `percent >= threshold`.
6. Report, then open the missing lines in the source and say what test would exercise each one.

## Report format

```text
src/m.py 1/2 missing 3
Diff coverage: 50.0%
```

One line per file: `path covered/executable` plus missing line numbers as ranges (`3-5, 9`). List unmeasured files separately. A Markdown variant for pull requests: `## Diff coverage: NN.N%` and a `File | Covered | Missing lines` table.

## Limits

- Line coverage only: no branch coverage, no LCOV or JaCoCo input.
- Counting by reading is reliable for small and medium diffs; for very large diffs or reports, work file by file and say which files were covered.
- Check that the report was produced from the same checkout as the diff when files are unmeasured.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
