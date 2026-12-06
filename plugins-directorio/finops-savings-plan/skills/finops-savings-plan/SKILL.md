---
name: finops-savings-plan
description: "Turn a cloud billing export and a resource inventory into a prioritized savings plan: rightsizing, reservations, scheduled shutdown and idle resources, with monthly savings estimates and shown arithmetic. Use when reducing a cloud bill from a billing export and resource inventory."
---

# FinOps savings plan

Turn a cloud billing export and a resource inventory into a prioritized savings plan with monthly estimates. Claude reads the CSV files you provide, never cloud accounts, and must show the arithmetic. Estimates are heuristics, never a guarantee.

## When to use

- "Help me reduce our cloud bill" with a cost export or inventory attached.
- "Should we buy reserved instances or a savings plan?"
- "Which resources can be shut down?"

## When NOT to use

- The cost of a pending Terraform change: use iac-cost-impact-review.
- LLM API spend: use llm-finops.
- Buying reservations or shutting down resources: you make changes in the provider.
- No billing export: the analysis needs a billing CSV and an inventory.
- A combined review of cost, backups and IaC: use cloud-finops-iac-pack.

## Procedure

1. Ask for the cost export (`service,resource_id,daily_cost`) and the inventory (`resource_id,type,size,environment,cpu_avg_pct,network_mbps,owner`) as CSV without credentials. Header names are case-insensitive and values are trimmed.
2. Sum `daily_cost` per service; list services by cost descending (ties alphabetical). Monthly cost = daily x 30 (state this assumption). Show the sums.
3. Scan the inventory by rule from [references/rules.md](references/rules.md): SK079-R04 idle, SK079-R06 no owner; then the manual rules R01, R02, R03, R05.
4. Review the findings with the user: peaks, contracts, standby systems.
5. Estimate savings per resource with the formulas in `references/rules.md`; present ranges and state every assumption.
6. Write the plan in phases: quick (idle, ownership), medium (rightsizing, shutdown schedules), commitment (reservations).

## Limits

Cost and utilization averages hide peaks; confirm with owners before any change.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
