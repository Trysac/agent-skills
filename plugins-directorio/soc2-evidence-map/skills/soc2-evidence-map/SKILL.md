---
name: soc2-evidence-map
description: "Map SOC 2 trust criteria to evidence found in a repo, IaC and CI config, and list gaps with suggested owners. Not legal or audit advice. Use when preparing for a SOC 2 audit or checking which evidence a repo already holds."
---

# SOC 2 evidence map

Not legal or audit advice. Criteria data last verified 2026-12-03; re-check before each delivery. This skill never certifies conformity: it says what the file review covers and what needs a human reviewer.

Map SOC 2 trust criteria to evidence found in a repository, IaC and CI configuration, and list the gaps with suggested owners. File-only: Claude reads file names and declarations and never queries cloud accounts.

## When to use

- "Prepare me for SOC 2." / "Which evidence do I hold in the repo for CC6?" / "Which gaps before the audit?"
- A repo with CI workflow folders, `terraform/` or `SECURITY.md`.

## When NOT to use

- An audit opinion or readiness sign-off: the map lists evidence and gaps; an auditor decides.
- Evidence that lives only in cloud consoles or HR systems.
- AI governance frameworks: use iso42001-evidence-pack or nist-ai-rmf-control-map.
- Secrets found in IaC: review them with iac-secrets-review.
- Privacy impact assessments: use dpia-privacy-by-design.

## Procedure

1. Confirm the scope: criteria and system.
2. For each rule SK052-R01 to R06 in [references/criteria.md](references/criteria.md), search the repository for the evidence described. Do not copy file contents into the report; cite file names and line numbers only.
3. A missing item is a gap, reported as `.:0: RULE message` (the repository root as location).
4. Match each gap to its criterion and suggested owner using the table.
5. For each gap, propose the minimal artefact and its owner; draft the missing policy documents with the user.
6. Remind the user that this does not replace an auditor, and quote the verification date.

## Limits

Heuristics only. Commented lines do not count as evidence. Settings made in a cloud console are invisible. Stale criteria data (R07) needs a manual re-check against the current criteria.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
