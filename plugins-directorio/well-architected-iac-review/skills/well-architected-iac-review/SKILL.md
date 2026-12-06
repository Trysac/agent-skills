---
name: well-architected-iac-review
description: "Review Terraform and Bicep files against reliability, security and cost pillars: single points of failure, missing backups, public exposure, unencrypted storage and oversized resources. Use when reviewing Terraform or Bicep architecture before production."
---

# Well-Architected IaC review

Review Terraform and Bicep files you own against reliability, security and cost pillars: single points of failure, missing backups, public exposure, unencrypted storage and oversized resources. Offline: Claude reads the files and executes nothing.

## When to use

- "Review my Terraform or Bicep architecture", "well-architected."
- Before moving a stack to production.
- Reviewing infrastructure modules.

## When NOT to use

- A specific plan with deletes and replacements: use terraform-plan-review.
- Secrets in the IaC: use iac-secrets-review.
- Cost of a pending change: use iac-cost-impact-review.
- Kubernetes manifests or Helm charts: use k8s-manifest-review or helm-chart-review.
- A formal provider Well-Architected review: this is an offline check against three pillars.

## Procedure

1. Locate `.tf` and `.bicep` files (skip `.terraform/` and `.git/`).
2. For each resource block apply the rules in [references/pillars-checklist.md](references/pillars-checklist.md): R03 unencrypted storage, R04 public exposure and R05 missing cost tags have precise detection rules; R01, R02, R06 and R07 are manual.
3. Group findings by pillar and order by severity and impact.
4. Propose code changes for each finding.
5. Write a Markdown report with a score per pillar: 100 minus 20 per error, 10 per warning (floor at 0). Show the arithmetic: for example 1 error and 2 warnings give 100 - 20 - 20 = 60.
6. Report findings as `file:line: RULE message`. Findings are prompts to look, not verdicts.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
