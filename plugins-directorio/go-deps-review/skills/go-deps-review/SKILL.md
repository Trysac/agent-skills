---
name: go-deps-review
description: "Review Go dependencies from go.mod and go.sum: replace directives, vanity imports, pseudo-versions, retracted or deprecated modules and licenses, producing a risk report. Use when auditing Go module dependencies."
---

# Go dependencies review

Offline review of Go module manifests (`go.mod` and `go.sum`). Claude reads the two files and produces a risk report; it suggests `govulncheck` but does not run it and uses no network.

## When to use

- "Review the dependencies in my go.mod."
- "Are there dangerous replace directives?"
- "Check for pseudo-versions or modules missing from go.sum."
- "Quick offline check before merging a dependency PR."

## When NOT to use

- Known CVEs: run `govulncheck ./...` yourself.
- Maven, Gradle or NuGet manifests: use jvm-dotnet-deps-review.
- Checking whether an imported package exists or was hallucinated: use hallucinated-dependency-check.
- Projects without go.mod and go.sum.
- A legal license opinion: license hints are triage only.

## Procedure

1. Locate `go.mod` and `go.sum` (a missing go.sum counts as empty; a missing go.mod stops the review).
2. Parse `go.mod` ignoring `//` comments: the `module` path (root org = first two path segments), `require` lines and blocks, `replace` lines and blocks.
3. SK007-R01, replace directives: flag a `replace` whose target starts with `./`, `../` or `/` (local path; fails in CI and release builds), or whose target's first two path segments differ from the source's and from the root module's (external fork bypassing upstream review).
4. SK007-R02, pseudo-versions: flag a required version matching `-YYYYMMDDhhmmss-<12 hex>` (14 digits then 12 lowercase hex). Prefer `vX.Y.Z` tags.
5. SK007-R03, go.sum completeness: every required module that is not replaced by a local path must appear as the first field of some go.sum line. Report modules that do not and suggest `go mod tidy`.
6. Also review by judgement: vanity imports, retracted or deprecated modules, license hints ([references/checklist.md](references/checklist.md)).
7. Suggest, without running: `govulncheck ./...`, `go mod why -m <module>`, `go mod verify`.
8. Present findings as `go.mod:LINE: RULE message` and a short risk summary.

## Limits

Offline only: no vulnerability data and no registry lookups.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
