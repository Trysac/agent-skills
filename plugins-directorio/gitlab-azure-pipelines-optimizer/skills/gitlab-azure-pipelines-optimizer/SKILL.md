---
name: gitlab-azure-pipelines-optimizer
description: "Optimize GitLab CI and Azure Pipelines YAML: add caching, parallel jobs, rules and path filters, interruptible runs and shallow clones. Use when a GitLab CI or Azure Pipelines run is slow or uses too many CI minutes."
---

# GitLab CI and Azure Pipelines optimizer

Static, offline review of `.gitlab-ci.yml` and `azure-pipelines.yml` to cut run time and CI minutes. Claude reads the pipeline files and keeps deployment semantics unchanged. Use on your own pipelines only.

## When to use

- "Speed up my pipeline" or "CI minutes are too high."
- A pipeline reinstalls dependencies on every run.
- `.gitlab-ci.yml` or `azure-pipelines.yml` is present and runs are slow.

## When NOT to use

- GitHub Actions workflows; for security of pipelines use agent-ci-hardening.
- Pipeline security (tokens, untrusted input): use agent-ci-hardening.
- Flaky tests causing reruns: use flaky-test-triage.
- Measured timing data: this review is static; confirm gains with real run times.
- Delivery metrics across the team: use dora-delivery-metrics-review.

## Procedure

1. Locate the pipeline files.
2. Apply the six rules in [references/rules.md](references/rules.md). R01 and R03 have precise detection; R02, R04, R05 and R06 are manual.
3. Review each finding with a qualitative saving (no invented minutes).
4. Apply a cache and path filters.
5. Keep deploy ordering and approvals as they are.
6. Write a Markdown report with before and after.

Output format: `file:line: RULE message`.

## Limits

Qualitative savings only; measure real runs.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
