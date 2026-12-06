---
name: api-docs-diataxis
description: "Structure API docs into Diataxis quadrants (tutorial, how-to, reference, explanation) and check that every example matches the OpenAPI spec or code. Use when documenting an API or reorganizing existing API docs."
---

# API docs with Diataxis

Structure API documentation into the four Diataxis quadrants and check that every example matches the OpenAPI spec or the code. Claude reads the docs and the spec; it sends no requests. Use on your own documentation only.

## When to use

- "Document this API." or "Reorganize my docs with Diataxis."
- "Are my request examples still valid?"
- "A getting-started tutorial is missing."

## When NOT to use

- Detecting breaking changes between two API versions: use api-breaking-change-policy.
- Designing tool definitions for agents: use mcp-tool-design.
- Testing examples against a running server: the check is offline.
- APIs with neither an OpenAPI spec nor readable source: nothing to verify examples against.
- Customer release notes: use release-notes-for-stakeholders.

## Procedure

1. Locate `openapi.yaml` and the `docs/` folder.
2. Gap check over every `.md` file under docs, by reading:
   - SK054-R02: no tutorial. Pass when a file path contains `tutorial`, `getting-started` or `quickstart`, or a heading matches `getting started`, `tutorial`, `quickstart` or `first steps`.
   - SK054-R06: no explanation page. Pass when a path contains `explanation`, `concepts`, `authentication` or `rate-limits`, or a heading matches `authentication`, `rate limit`, `concepts` or `background`.
   - SK054-R07: broken internal link. For each Markdown link `](target)` that is not an absolute URL, resolve the path (leading `/` relative to the docs folder, otherwise relative to the file) and report if it does not exist. Anchors after `#` are ignored.
3. Classify each page into one quadrant using [references/quadrants.md](references/quadrants.md); split pages that mix quadrants.
4. Compare every example with the spec: path, method, parameters and the response code shown must be declared in the spec. List mismatches with file and line.
5. Propose a skeleton per quadrant, then write the missing pages with examples copied from the spec.
6. Re-check until no finding remains.

## Output

`file:line: RULE message` per finding, then the page-to-quadrant table, example mismatches, and the pages written.

## Limits

Links inside code fences are not skipped by the simple link rule; skip them by judgement. No live testing.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
