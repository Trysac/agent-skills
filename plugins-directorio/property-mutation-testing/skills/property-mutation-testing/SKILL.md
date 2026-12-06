---
name: property-mutation-testing
description: "Guide property-based testing (jqwik, rapid, FsCheck) and mutation testing (PIT, Stryker.NET, go-mutesting): derive properties, configure tools and triage surviving mutants. Use when tests are weak and need property-based or mutation testing."
---

# Property and mutation testing

Strengthen weak tests with property-based testing (jqwik, rapid, FsCheck) and mutation testing (PIT, Stryker.NET, go-mutesting) in JVM, Go and .NET codebases. Claude derives properties by reading code and triages mutation reports you export; it does not run the tools.

## When to use

- "Add property-based tests" or "derive jqwik, rapid or FsCheck properties."
- "Do my tests actually catch bugs?" or "set up mutation testing."
- "PIT mutants are surviving" or "triage surviving mutants."
- "Configure Stryker.NET or go-mutesting."

## When NOT to use

- Code with no tests: start with characterization-tests or go-test-craft.
- Spotting empty or tautological tests: use ai-test-reviewer.
- Flaky failures: use flaky-test-triage.
- Very slow suites where a full mutation run is unaffordable: scope to changed modules.
- Frameworks outside the six named tools.

## Procedure

1. Identify candidate properties (SK017-R01 to R05) using [references/rules.md](references/rules.md): `encode`/`decode` pairs (roundtrip), `normalize`/`sanitize` functions (idempotence), `sort` routines (ordering plus permutation). Audit existing property tests for constant generators and trivial assertions.
2. Write property tests with the project's framework.
3. Ask the user to run the mutation tool and export the report (PIT XML recommended).
4. Triage the PIT XML by reading each `<mutation status=...>`:
   - KILLED, TIMED_OUT, MEMORY_ERROR count as killed.
   - NO_COVERAGE: SK017-R08.
   - SURVIVED, NON_VIABLE or RUN_ERROR: a boundary mutator (name contains `conditionalsboundary` or `boundary`) is R06; a return or `emptymethod` mutator is R07; text containing `equivalent`, `hashcode` or `tostring` is R10 (review, never silently discard).
5. Compute the mutation score and apply R09.
6. Iterate with targeted unit or property tests until the score meets the threshold (default 70%).
7. Report `source:line: RULE message`.

## Formula (show the arithmetic)

mutation score = floor(killed x 100 / total), where total is every mutation in the report. Example: 60 killed of 80 gives floor(6000 / 80) = 75%, which meets the 70% threshold; 55 of 80 gives floor(5500 / 80) = 68%, a SK017-R09 finding.

## Limits

Guidance and triage only. An empty or corrupt report is an input error.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
