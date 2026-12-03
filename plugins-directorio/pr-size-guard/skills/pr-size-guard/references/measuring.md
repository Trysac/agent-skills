# Measuring and slicing rules

## Inputs

The user supplies one of:
- `git diff --numstat origin/main...HEAD` output: `<added>\t<deleted>\t<path>` per line; `-\t-\t<path>` marks a binary file. A malformed line (not three tab-separated fields, non-integer or negative counts) means stop and name the line number. Exact and fastest.
- A unified diff (`git diff origin/main...HEAD`): count the `+` and `-` lines inside hunks; `+++` / `---` headers and `\ No newline at end of file` are not counted. The path comes from `+++ b/<path>` (or `--- a/<path>` for deletions).

Claude does not run git by itself; ask the user to produce the file, or run the command only if the user allows it.

## What counts

- Lines = added + deleted per file. Binary files count 0.
- Renames (`old => new`, `pre/{old => new}/post`) are counted at the new path.
- Default ignore list: `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `poetry.lock`, `uv.lock`, `Cargo.lock`, `go.sum`, `*.min.js`, `*.snap`, `vendor/**`, `dist/**`, `node_modules/**`, `__snapshots__/**`. A pattern is either a file-name glob without `/` (matched on the base name) or `dirname/**` (any path segment equal to `dirname`). Use another list if the user supplies one.

## Status

Defaults: `ok` up to 400 counted lines, `warn` up to 1000, `fail` above. The warn and fail thresholds can be changed by the user (warn must be lower than fail).

## Output

```
status: warn (512 lines counted, 2000 ignored)
slice 1: src (480 lines, oversized)
slice 2: docs, tests (190 lines)
```

## Slice packing

Group counted files by the first N directory segments of each path (default N = 1: `src/api/users.py` is `src`; at N = 2 it is `src/api`). Root-level files are grouped as `.`. Sort groups by lines (largest first), then name, and pack first-fit under the slice limit (default 400). A group larger than the limit becomes its own `oversized` slice; list oversized slices first. For an oversized slice, regroup at depth 2 to split it by sub-directory.

## Limits

Directory grouping does not know about code dependencies. A suggested slice is a size-based starting point; check that each part builds and passes tests on its own before opening it as a PR.
