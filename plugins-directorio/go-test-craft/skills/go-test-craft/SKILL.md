---
name: go-test-craft
description: "Write and review idiomatic Go tests: table-driven subtests, t.Helper, t.Parallel, fuzz targets and -race checks, against ten written rules. Claude reads the code and applies the rules. Use when writing, reviewing or fixing *_test.go files, or when Go tests are flaky."
---

# Go Test Craft

Write Go tests that name every case, fail with a useful message, fuzz the parsers and run under the race detector. Claude applies the rules below by reading the code. This skill bundles no program; if the user wants test results, Claude can run the project's own `go test` command only with the user's permission.

## When to use

- "Write tests for this Go function" or "make these tests table-driven".
- "Fuzz this parser."
- "Run the tests with -race" or "this test is flaky".
- Reviewing a change that touches `*_test.go`.

## Procedure

1. Find the package and read the `go` directive in `go.mod`. Below 1.22, a loop variable captured by a parallel subtest is shared: rebind it (`tc := tc`).
2. List what needs tests: exported functions with no test in the same package, and every exported `Parse*`, `Decode*`, `Unmarshal*`, `Lex*`, `Tokenize*` or `Scan*` function that takes `[]byte` or `string`.
3. Write table-driven tests: a slice of structs with a `name` field, one `t.Run(tc.name, ...)` per case, failures that print got and want. See [references/table-driven.md](references/table-driven.md).
4. Add a `FuzzXxx` target with `f.Add` seeds for each parser. See [references/fuzz.md](references/fuzz.md).
5. Recommend `go test -race ./...`. If the project's CI recipe never passes `-race` and the code uses `sync` or goroutines, say so. See [references/race.md](references/race.md). Run it only if the user allows.
6. Review the test files against the rules below and fix every finding.
7. Report: tests added or changed, findings fixed, risks left (for example a goroutine that still calls `t.Fatal`).

## Rules

| id | severity | rule |
|---|---|---|
| SK011-R01 | warn | Three or more sequential cases checking the same function: use a table. |
| SK011-R02 | warn | A table loop must use `t.Run` and every case needs a name. |
| SK011-R03 | error | Before Go 1.22, rebind the loop variable before `t.Parallel()`. |
| SK011-R04 | warn | A helper that receives `*testing.T` calls `t.Helper()` first. |
| SK011-R05 | warn | No `time.Sleep` in tests: wait on a channel or use a fake clock. |
| SK011-R06 | error | Every test checks something (`t.Error`, `t.Fatal`, `t.Run` or a helper given `t`). |
| SK011-R07 | warn | A `reflect.DeepEqual` failure prints got and want, or a diff. |
| SK011-R08 | warn | Every parser of `[]byte` or `string` has a Fuzz target. |
| SK011-R09 | warn | Code that uses `sync` or goroutines runs `go test -race` in CI. |
| SK011-R10 | error | Never call `t.Fatal`/`t.FailNow` from a goroutine other than the test's. |

## How to check the line-level rules by reading

Ignore text after `//`. Skip `vendor/`, `testdata/` and hidden folders.

- **R04**: in a `_test.go` file, a top-level function whose name does not start with `Test`, `Benchmark` or `Example` and whose parameters include `*testing.T`, `*testing.B`, `*testing.F` or `testing.TB` is a helper. It must call `.Helper()` before the closing `}` at column 0. Report at the `func` line: `helper <name> does not call t.Helper()`.
- **R05**: any `time.Sleep(` in a `_test.go` file. Report at that line.
- **R08**: in a non-test file, a top-level `func` named `Parse*`, `Decode*`, `Unmarshal*`, `Lex*`, `Tokenize*` or `Scan*` whose parameters include `[]byte` or a `string`. It is covered if a `FuzzXxx` function in the same directory is named `Fuzz<Name>`, or its body mentions the function name. Otherwise report `parser <Name> takes text input but has no Fuzz target`.
- R01, R02, R03, R06, R07, R09 and R10 are applied by reading the code with the table above.

Report line format: `file:line: SK011-Rnn severity message`, sorted by file, line, rule.

## Output format for the report

```
## Go tests: <package>
- Added: TestParseConfig (6 cases), FuzzParseConfig (3 seeds)
- Fixed: SK011-R04 assertEqual, SK011-R05 worker_test.go:10
- go test -race ./...: ok | not run
- Risks left: <none | list>
```

## Limits

Reading-based review that expects gofmt-formatted code. The skill does not measure coverage and does not generate mocks.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
