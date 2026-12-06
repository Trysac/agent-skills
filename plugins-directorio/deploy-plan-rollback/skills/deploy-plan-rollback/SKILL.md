---
name: deploy-plan-rollback
description: "Generate and validate canary or blue/green deployment plans with traffic steps, metric gates, bake times and explicit rollback criteria, including database migration order. Use when planning or reviewing a production rollout."
---

# Deploy plan and rollback

Generate and validate canary or blue/green deployment plans with traffic steps, metric gates, bake times and explicit rollback criteria, including database migration order. Claude writes and validates plans; it does not shift traffic.

## When to use

- "Plan a canary or blue/green deployment for this service."
- "Define rollback criteria, metric gates and bake times."
- "Validate my deploy-plan.yaml."

## When NOT to use

- Classifying the risk of one pull request: use pr-risk-rollback.
- Writing the migration itself: use zero-downtime-migrations.
- Defining the SLOs that gate the rollout: use sre-runbooks-slo.
- Mobile app store releases: use mobile-store-release-gate.
- Executing the rollout.

## Procedure

1. Ask for the service name, strategy (`canary` or `bluegreen`), traffic steps, metric gates and the rollback command.
2. Write `deploy-plan.yaml` from [references/plan-template.md](references/plan-template.md).
3. Complete steps, thresholds, bake durations and the rollback block. If a database migration is involved, add a `migrations:` section stating the order: expand first (backward compatible), deploy, then contract only after the rollout is stable.
4. Validate the file by reading it (top-level keys: `service`, `strategy`, `owner`, `channel`, `steps`, `gates`, `rollback`, `migrations`):
   - SK048-R01: `rollback:` must define non-empty `condition`, `threshold` and `command`. Report at the `rollback` line.
   - SK048-R02: `gates:` must exist, and every gate needs a non-empty `metric` and `threshold`. Report `gate #N missing metric or threshold`.
   - SK048-R04: `steps:` must exist, and every step needs a positive `bake` (empty, `0`, `0s`, `0m` and `none` fail). Report `step #N missing positive bake observation time`.
5. Fix findings and present the validated checklist. Output format `file:line: RULE message`.

## Limits

Validates structure, not whether the thresholds are sensible for the service.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
