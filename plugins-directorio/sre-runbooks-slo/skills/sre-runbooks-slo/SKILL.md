---
name: sre-runbooks-slo
description: "Write incident runbooks and define SLOs, and write Prometheus multi-window burn-rate alert and recording rules from an SLO definition with runbook links. Use when defining SLOs, burn-rate alerts or incident runbooks."
---

# SRE runbooks and burn-rate SLOs

Write incident runbooks, define SLOs, and derive Prometheus multi-window burn-rate recording and alert rules from a YAML SLO. File-only: Claude has no metrics access, so you bring the numbers. Show the threshold arithmetic.

## When to use

- Write an incident runbook for a paging or ticket alert.
- Define an availability or latency SLO (for example 99.9% over 30 days) in `slo.yaml`.
- Generate or check Prometheus multi-window burn-rate rules.
- Validate `slo.yaml` and runbook sections by reading them.

## When NOT to use

- LLM-specific incidents: use llm-incident-runbook.
- Backup and restore procedures: use backup-dr-restore-runbook.
- Monitoring stacks other than Prometheus.
- Choosing SLO targets from live data.
- Delivery metrics: use dora-delivery-metrics-review.

## Procedure

1. Identify the service, SLI kind (availability or latency), owner and objective strictly between 0 and 1.
2. Create or inspect `slo.yaml` with `service`, `owner`, `objective`, `window`, `sli.good` and `sli.total`.
3. Validate with SK049-R01, R02, R03 and R08 from [references/rules.md](references/rules.md).
4. Compute the burn-rate thresholds with the formula there, showing the arithmetic, and write the recording and alert rules.
5. Author each alert's runbook from the template; check the six sections (SK049-R07).
6. Report `file:line: RULE message` and re-check until clean.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
