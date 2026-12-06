---
name: cloud-finops-iac-pack
description: "Orchestrates an integral cloud cost and infrastructure review: savings plan, IaC cost impact, backup and DR runbook, Well-Architected IaC review and Helm chart review. Use when cloud spend and infrastructure-as-code need to be reviewed together."
---

# Cloud FinOps and IaC pack

Routes an end-to-end review of cloud spend and infrastructure code to five component skills and merges their findings into one report. This file holds the routing and the flow; the review rules live in the component skills. Claude reads files only.

## When to use

- "Review our cloud cost, Terraform or Bicep, Helm charts and recovery together."
- "Give me an integral review of savings, IaC change impact, backups, architecture and charts."

## When NOT to use

- Only one concern: call finops-savings-plan, iac-cost-impact-review or helm-chart-review directly.
- LLM spend: use llm-finops.
- Secrets in IaC: use iac-secrets-review.
- Plan delete and replace risks: use terraform-plan-review.
- Applying changes in the cloud: every route is offline and file-based.

## Component skills

| Skill | Area |
|---|---|
| finops-savings-plan | commitments and savings options (base step) |
| iac-cost-impact-review | cost delta of IaC changes |
| backup-dr-restore-runbook | backup, restore and DR runbook (criticality source) |
| well-architected-iac-review | architecture review of IaC against pillars |
| helm-chart-review | Helm chart values and templates |

## Procedure

1. Inventory by file name only. Classify files in the folder: `*.tf` terraform, `*.bicep` bicep, `Chart.yaml` helm-chart, `values*.yaml` helm-values, `*runbook*.md` runbook, `*cost*.csv` cost-export. Decide which steps apply from the kinds present.
2. Apply backup-dr-restore-runbook to the runbook first. Mark every component it declares critical; these are excluded from savings recommendations.
3. Apply finops-savings-plan to the cost export, skipping components marked critical.
4. Apply iac-cost-impact-review to IaC changes, using the cost baseline from step 3.
5. Apply well-architected-iac-review and helm-chart-review to IaC and chart files.
6. Merge findings into one report: inventory, findings per component skill, savings with their source file, skipped steps and the reason.

If a component skill is not installed, name it and skip that step.

## Rules

- Never recommend a saving on a component the runbook marks critical.
- No cost figure without its source file.
- Use inline sample data only; never reproduce real account identifiers.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
