# Go dependency review checklist

## Offline checks
- SK007-R01 replace directives: a replace to `./`, `../`, `/` or an external fork. Local paths fail in CI and release builds; forks bypass upstream review.
- SK007-R02 pseudo-versions: versions matching `-YYYYMMDDhhmmss-abcdef123456`. Prefer immutable semantic tags (`vX.Y.Z`).
- SK007-R03 go.sum completeness: every required module not replaced by a local path has a go.sum entry. Run `go mod tidy` if entries are missing.

## Judgement checks
- Vanity import paths that hide the real host.
- Modules marked retracted or deprecated in their own go.mod.
- License hints from module names or vendored LICENSE files (triage, not a compliance verdict).

## Follow-up commands to suggest (not to run automatically)
- `govulncheck ./...`
- `go mod why -m <module>`
- `go mod verify`
