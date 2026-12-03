# How diff coverage is computed

## Inputs

- Unified diff. Added lines are collected per new-side path with their new-side
  line numbers. The `a/` and `b/` prefixes are stripped, `\ No newline at end of file` is
  ignored and CRLF is tolerated. Files whose new path is `/dev/null` are skipped.
- Coverage report, Cobertura XML or coverage.py JSON.
  - Cobertura: every `class` element's `filename` and its `lines/line` entries (`number`,
    `hits`). Backslashes become `/` and leading `./` is removed. If several classes list the
    same line, it is covered when any has `hits > 0`.
  - coverage.py JSON: `files.<path>.executed_lines` are covered and
    `files.<path>.missing_lines` are not.

## Path matching

A diff path matches a coverage path when they are equal, when the diff path ends with
`/` plus the coverage path, or when the coverage path ends with `/` plus the diff path. The
longest matching coverage path wins. Two different paths of equal length that both match stop
the review with `ambiguous_path` (ask the user which report path is right). A diff path with no match is listed as unmeasured and does not
count toward the percentage.

## Percentage

```
percent = covered changed lines * 100 / executable changed lines   (rounded half up, 1 decimal)
```

A changed line is executable when the coverage report has an entry for it. A threshold passes
when `percent >= threshold`; if there are no executable changed lines the run passes.

## Output

- Text: one line per file, `path covered/executable [missing ranges]`, then `Diff coverage: NN.N%`.
- Markdown (for a pull request comment): `## Diff coverage: NN.N%` and a `File | Covered | Missing lines` table.

## Problems to report instead of guessing

| Code | Cause |
|---|---|
| `invalid_diff` | A hunk header is malformed. |
| `unsafe_xml` | The XML contains `<!DOCTYPE` or `<!ENTITY`: do not interpret it; ask for a clean report. |
| `invalid_report` | Malformed XML or JSON, missing `files`, or an unrecognised format. |
| `ambiguous_path` | Two coverage paths of equal length match one diff path. |
