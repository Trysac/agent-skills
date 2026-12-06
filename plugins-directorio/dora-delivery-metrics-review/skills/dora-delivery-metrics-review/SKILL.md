---
name: dora-delivery-metrics-review
description: "Compute DORA metrics (lead time, deploy frequency, change failure rate, recovery time) from provided CSV data, interpret the bands and propose actions, showing the arithmetic. Use when measuring DORA metrics or explaining a change in delivery performance."
---

# DORA delivery metrics review

Compute the four DORA metrics from CSV data you provide, interpret the bands and propose actions. Claude reads the exported file; it pulls nothing from GitHub, GitLab or incident tools. Always show the arithmetic.

## When to use

- "Compute our DORA metrics."
- "What is our lead time for changes?"
- "Why is our change failure rate rising?"
- "Give me a delivery improvement plan from deploys.csv."

## When NOT to use

- Pulling data from GitHub, GitLab or an incident tool: export CSV first.
- Individual performance evaluation: DORA describes a delivery system, not people.
- Speeding up a slow pipeline: use gitlab-azure-pipelines-optimizer.
- Defining service SLOs: use sre-runbooks-slo.
- Rollout and rollback plans: use deploy-plan-rollback.

## Procedure

1. Ask for a CSV with the columns `commit_at`, `deploy_at`, `failed`, `restored_at` (header names case-insensitive). Timestamps are ISO-8601 (a space instead of `T` is fine; a UTC offset is honored).
2. Validate each row. SK063-R06: report `file:line` for an unparseable timestamp or a `deploy_at` earlier than `commit_at`, and exclude that row from lead time.
3. Compute with the formulas below, showing each number.
4. Apply the rules: SK063-R01 median lead time above 168 hours; SK063-R05 fewer than 20 deploys (every metric is unreliable; say so first); SK063-R06 inconsistent dates.
5. Place each metric in a band using [references/dora-definitions.md](references/dora-definitions.md).
6. Relate findings to likely causes and propose three prioritized actions.
7. State the data limits: small samples, one team, no individual comparison.

## Formulas

- Lead time per deploy (hours) = (deploy_at - commit_at) / 3600 seconds.
- Median lead time: sort the lead times ascending; with n odd take element (n+1)/2; with n even take the mean of elements n/2 and n/2+1. Report to two decimals.
- Deploy frequency = number of deploys / number of weeks between the first and last deploy_at (minimum 1 week).
- Change failure rate = failed deploys / total deploys (failed is true, 1 or yes).
- Recovery time per failed deploy (hours) = (restored_at - deploy_at) / 3600; report the median.

### Worked example

Lead times in hours for 6 deploys: 2, 6, 10, 30, 50, 100. Sorted already; n = 6 is even, so median = (10 + 30) / 2 = 20.00 hours, which is under 24 h (elite band) but note R05: 6 < 20 deploys, so unreliable.
With 5 deploys (2, 6, 10, 30, 50) the median is the 3rd value = 10.00 hours.
Failure rate: 1 failed of 5 deploys = 1 / 5 = 20% (low band, above 15%).

## Limits

Report teams, never individuals. Small samples and a single team limit the conclusions.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
