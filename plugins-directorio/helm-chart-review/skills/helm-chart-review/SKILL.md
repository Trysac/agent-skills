---
name: helm-chart-review
description: "Review Helm charts from files or rendered output: values design, template hygiene, resource limits, security context, probes and image tags. Use when reviewing a Helm chart or its rendered templates."
---

# Helm chart review

Review Helm charts from files or `helm template` output. Offline: Claude never runs helm and never contacts a cluster.

## When to use

- "Review this Helm chart" (a directory with `Chart.yaml` and `templates/`).
- "Help me design values.yaml."
- "Here is the helm template output, review it."

## When NOT to use

- Plain rendered manifests with no chart: use k8s-manifest-review.
- Secrets in values files: use iac-secrets-review.
- Live release state in a cluster.
- Image hardening: use dockerfile-hardening.
- Rollout strategy across environments: use deploy-plan-rollback.

## Procedure

1. Read `Chart.yaml`, `values.yaml` and the templates.
2. Apply the seven rules in [references/rules.md](references/rules.md). R02 and R05 have precise detection; the rest are read by judgement.
3. Propose safe defaults for values.
4. Fix the templates.
5. Write a Markdown report as `file:line: RULE message`.

## Limits

Heuristic, file-based review.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
