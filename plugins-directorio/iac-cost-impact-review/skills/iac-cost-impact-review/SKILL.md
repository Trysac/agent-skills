---
name: iac-cost-impact-review
description: "Estimate the monthly cost impact of a Terraform plan JSON using a price table you provide: added, changed and removed resources and costly items, with shown arithmetic. Use when a Terraform plan changes resources and its monthly cost impact is needed."
---

# IaC cost impact review

Estimate the monthly cost impact of a Terraform plan JSON (`terraform show -json`) using a price table you provide. Claude reads the plan and does the arithmetic by hand, showing every step. Estimates are only as current as your price table; never print sensitive attribute values from the plan.

## When to use

- "A terraform show -json plan is attached: how much will this cost?"
- "Instance or disk sizes change in this infrastructure pull request."

## When NOT to use

- Delete and replace risks in the plan: use terraform-plan-review.
- Exact invoice figures.
- Reducing current spend on existing resources: use finops-savings-plan.
- Raw HCL without a plan: run `terraform show -json` first.
- Bicep or CloudFormation changes.

## Procedure

1. Get the plan JSON and the user's price table (monthly, one currency, a date). Never invent prices.
2. List `resource_changes`: for each, the `type`, `address` and `actions` (`create`, `update`, `delete`, `replace` = delete + create). Count resources per type.
3. SK080-R03: a resource being created whose type is `aws_nat_gateway`, `aws_lb`, `aws_alb`, `aws_elb` or `aws_vpn_connection` has a fixed recurring cost; report `plan.json:LINE: SK080-R03 fixed recurring cost resource added (type)`.
4. Price each change with the formulas below. SK080-R04: a type with no price makes the estimate incomplete; list it and say so.
5. SK080-R02: a single new resource above 100 (in the price table's currency) is flagged as expensive. SK080-R05: larger instance or disk sizes raise the bill. SK080-R01: compare the delta with the budget the user gave.
6. Suggest cheaper alternatives for costly items.
7. Write a short Markdown summary for the pull request.

## Formulas (show the arithmetic)

- Created resource: + price(type or size).
- Deleted resource: - price(before).
- Updated resource: + price(after) - price(before).
- Replaced resource: price(after) - price(before) (delete plus create).
- Monthly delta = sum of created + sum of (after - before) for updates - sum of deleted.
- Annual delta = monthly delta x 12.

### Worked example (fictional price table, monthly)

Table: small instance 30.00, large instance 120.00, NAT gateway 33.00, 100 GB disk 10.00.
Plan: create 1 NAT gateway; update an instance small to large; delete one 100 GB disk.
- Created: +33.00
- Update: 120.00 - 30.00 = +90.00
- Deleted: -10.00
- Monthly delta = 33.00 + 90.00 - 10.00 = +113.00; annual = 113.00 x 12 = 1356.00.
- Flags: R03 (NAT gateway), R05 (larger instance); the NAT gateway alone is under 100, so no R02.

## Limits

Estimates exclude usage-based charges (traffic, requests) unless the price table includes them.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
