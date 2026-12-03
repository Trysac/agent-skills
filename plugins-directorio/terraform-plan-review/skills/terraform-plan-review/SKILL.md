---
name: terraform-plan-review
description: "Review a terraform show -json plan: flag deletes and replacements, severity for stateful resource types, surface drift, give a rough monthly cost reading and a go/no-go verdict. Claude reads the JSON file only; no cloud access and no Terraform runs. Use before anyone runs terraform apply."
---

# Terraform plan review

Review a plan file before anyone runs `terraform apply`. Claude works on the JSON file only: it never runs Terraform, never connects to a cloud account and never prints attribute values (names only).

## When to use

- "Review this plan before applying", "what gets destroyed or replaced?", "how much would the monthly cost change?", "is there drift?"
- A `plan.json` file or the output of `terraform show -json`.

## Procedure

1. Ask the user to produce the file: `terraform plan -out=tfplan && terraform show -json tfplan > plan.json`. Claude does not run Terraform.
2. Check the file is a complete plan: it has `format_version`, ends with a closing brace and contains `resource_changes`. If truncated or not a plan, stop and say so.
3. Read `resource_changes[]` (skip entries with `"mode":"data"`). For each, look at `change.actions`: `["create"]`, `["update"]`, `["delete"]`, or a replacement (`["delete","create"]` or `["create","delete"]`). Count creates, updates, deletes, replacements. With a large file, use Grep for `"actions":` and read only the entries that delete or replace.
4. Report each delete as `SK046-R01 [severity] address: delete` and each replacement as `SK046-R02 [severity] address: replace`. Severity is `high` when the resource type holds state (list in [references/destructive-types.md](references/destructive-types.md)), otherwise `medium`.
5. For each delete or replace say what is lost and why it happens (immutable attribute, rename without a `moved` block, provider default). Report the attribute names in `change.replace_paths` (names only, never values).
6. Check `resource_drift[]`: each entry is `SK046-R05 [medium] address: drift` (the real world differs from the state, so apply will also change that).
7. Give a rough cost reading only as an approximation and state the assumptions ([references/reading-a-plan.md](references/reading-a-plan.md)).
8. Recommend `lifecycle { prevent_destroy = true }`, a `moved` block for a rename, or applying in stages.
9. Print a count line, `# create N update N delete N replace N drift N`, and end with a verdict.

## Verdict guide

- Stop: a stateful resource is deleted or replaced, or a network rule opens to the whole internet.
- Apply with changes: other deletes, drift, a rename without `moved`, unpinned versions.
- Apply: only creates and in-place updates.

## Limits

- Costs are rough figures, not prices from a cloud. Always call them approximate.
- The plan shows what Terraform will do, not whether the change is safe for the application.
- Never claim a plan is safe; say what the file shows and what it cannot show.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
