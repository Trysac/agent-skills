---
name: iac-secrets-review
description: "Find secrets in Terraform, Helm and Kustomize files and plan migration to SOPS, Vault or external-secrets. Reports locations and rule IDs only and never reproduces a secret value. Use when auditing infrastructure-as-code for committed secrets."
---

# IaC secrets review

Find secrets in Terraform, Helm and Kustomize files and plan their migration to SOPS, Vault or external-secrets. Report locations and rule IDs only: never print, copy, summarize or log a secret value, and never include one in a patch or diff.

## When to use

- "Are there secrets in my Terraform or Helm files?"
- "Migrate this secret to external-secrets."
- "Encrypt values.yaml with SOPS."
- "How do I use Vault with this Terraform module?"
- Reviewing `values.yaml`, `*.tfvars`, `*.tf` or `kustomization.yaml`.

## When NOT to use

- Secrets in application code, git history or CI variables: use a general secret scanner.
- A secret in an approved agent command: use agent-config-audit.
- Rotating or revoking a found secret: rotation happens in the provider.
- Reviewing the infrastructure change itself: use terraform-plan-review or helm-chart-review.
- IaC formats other than Terraform, Helm and Kustomize.

## Safety invariant

Decide from key names, file types and shapes. When you read a file, do not repeat any value that follows a sensitive key; write only `file:line: RULE message`, and in any suggested replacement use placeholders such as `<REPLACE_WITH_SECRET_REF>`.

## Procedure

1. Walk the files (`.tf`, `.tfvars`, `.yaml`, `.yml`, `.pem`, `.key`, `.tfstate`) and apply the rules in [references/rules.md](references/rules.md).
2. Classify each finding as a real secret, a sample placeholder, or an already-safe reference (`var.`, `existingSecret`, `ExternalSecret`, a `${...}` or `REPLACE_` placeholder).
3. Choose a migration target: SOPS (GitOps encrypted files), Vault (dynamic or KV secrets), or external-secrets (Kubernetes `ExternalSecret`).
4. Produce the migration plan and a redacted skeleton that replaces literals with placeholders or external references.
5. The user stores the secret value directly in SOPS, Vault or their cloud secret manager, outside the session.
6. Re-check until no finding remains.
7. Remind the user to rotate every exposed credential and purge it from git history.

## Limits

Key-name heuristics: a secret under an innocuous key name is not found, and a placeholder can be flagged.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
