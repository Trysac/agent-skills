# Scoring

Score = impact x likelihood, both 1 to 5.

- Impact: cost to the business if the module fails (5 = money, data loss or security).
- Likelihood: how probable a defect is (change rate, complexity, age).
- Rank by score, then by recent changes, then by fewer tests.
- A score of 12 or more is high risk; impact 4 or more is critical.

## Checklist

- Every module has an impact and a likelihood.
- Every module of impact 4 or 5 has tests (R01).
- Frequently changed modules have regression tests (R03).
- Every row is complete (R06).
- The plan names what is tested first and when the effort is enough.
