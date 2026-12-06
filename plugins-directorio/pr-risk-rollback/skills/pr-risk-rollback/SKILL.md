---
name: pr-risk-rollback
description: "Classify a pull request by risk from its diff (migrations, config, auth, public API, dependencies) and write a rollback plan. Use when a pull request is about to be merged or released, or when asked about blast radius."
---

# PR risk and rollback

Classify a pull request's blast radius from its unified diff and prepare a concrete rollback plan before merging. Claude reads the diff file; use it on your own code changes.

## When to use

- "What risk does this PR have?"
- "Prepare the rollback plan."
- "Can we merge this today?"
- PRs touching SQL migrations, `.tf` infrastructure, CI workflows, auth modules or `openapi.yaml`.

## When NOT to use

- Planning the rollout of a release across environments: use deploy-plan-rollback.
- Zero-downtime schema changes: use zero-downtime-migrations.
- Public API changes that break consumers: use api-breaking-change-policy.
- A line-by-line code review: this reads paths and hunks for risk signals, not correctness.
- Release notes for stakeholders: use release-notes-for-stakeholders.

## Procedure

1. Get the diff as a file (`git diff base...head`). An empty diff or one with no file headers is an input error.
2. Walk each file section (`+++ b/path`) and apply rules SK014-R01 to R09 from [references/rules.md](references/rules.md). Report `file:line: RULE message`.
3. Overall risk level = the highest base level among triggered rules (Critical, High, Medium; none triggered means Low).
4. Check that high-risk changes include tests (R08) and a runtime feature toggle (R09).
5. Draft the rollback steps from the table (revert, flag off, inverse migration, expand/contract) with concrete commands, owner roles and a verification window.
6. Post the risk summary and rollback checklist on the pull request.

## Limits

Path and keyword heuristics. A test or flag elsewhere in the repository is not seen.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
