---
name: risk-based-test-strategy
description: "Build a risk-based test strategy: score modules by impact and likelihood, compare with existing tests and rank what to test first instead of chasing a coverage percentage, with shown arithmetic. Use when deciding what to test first or setting a test strategy."
---

# Risk-based test strategy

Decide what to test first by scoring modules on impact and likelihood and comparing the score with existing tests, instead of chasing a coverage percentage. Claude computes the scores by hand from your inventory and must show the arithmetic.

## When to use

- "What should I test first?" or "we need a test strategy."
- "A minimum coverage target is being demanded."
- "Payments, auth or data modules have few tests."
- "We need a test plan for a release."

## When NOT to use

- Writing the tests: use go-test-craft, characterization-tests or contract-testing-pact.
- Fixing flaky tests: use flaky-test-triage.
- Measuring test effectiveness: use property-mutation-testing.
- Scoring without impact input: the ranking needs your impact and likelihood judgments.
- Risk of a single pull request: use pr-risk-rollback.

## Procedure

1. List the modules with impact (1 to 5) and likelihood (1 to 5) judged with the user using [references/scoring.md](references/scoring.md).
2. Build `modules.csv` with columns `module,impact,likelihood,tests,changes,kinds`. `kinds` is an optional `;`-separated list from unit, contract, e2e, regression, error, boundary, lines.
3. Validate each row. SK093-R06: a row is invalid when it has fewer than 5 or more than 6 fields, an empty module, impact or likelihood outside 1-5, non-integer tests or changes, or an unknown kind. Report `file:LINE: SK093-R06 incomplete or invalid row` and exclude it.
4. Score and rank with the formulas below, showing the table.
5. Findings: SK093-R01 a module with impact 4 or 5 and 0 tests; SK093-R03 a module with 5 or more recent changes and no `regression` kind.
6. Cross the ranking with existing tests and recent changes.
7. Deliver a prioritized plan with a sufficiency criterion per module (what is enough, and when to stop).

## Formulas

- score = impact x likelihood (1 to 25). High risk: score of 12 or more. Critical: impact of 4 or more.
- Rank by score descending; ties by changes descending, then tests ascending, then module name.

### Worked example

| module | impact | likelihood | tests | changes | kinds |
|---|---|---|---|---|---|
| payments | 5 | 4 | 0 | 6 | unit |
| auth | 5 | 3 | 12 | 2 | unit;regression |
| reports | 2 | 2 | 1 | 1 | unit |

Scores: payments 5 x 4 = 20, auth 5 x 3 = 15, reports 2 x 2 = 4. Rank: 1 payments, 2 auth, 3 reports.
Findings: payments has impact 5 and 0 tests (R01); payments has 6 changes (at least 5) and no regression kind (R03).

## Limits

Scores are only as good as the impact and likelihood judgments.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
