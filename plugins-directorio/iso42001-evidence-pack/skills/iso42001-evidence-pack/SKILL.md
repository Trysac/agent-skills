---
name: iso42001-evidence-pack
description: "Build an ISO/IEC 42001 AI management system pack: scope, AI policy and an evidence register mapped to clauses, with gaps. Not legal or certification advice. Use when drafting an ISO 42001 AI policy, scope or evidence register."
---

# ISO 42001 evidence pack

Build an ISO/IEC 42001 AI management system pack: scope, AI policy and an evidence register mapped to clauses, with gaps. Not legal advice. Clause data last verified 2026-12-03; re-check before each delivery. This skill does not certify conformity: it structures what the team already does and lists what a human must review.

## When to use

- "We need an AI policy according to ISO 42001."
- "Define the scope of the AI management system."
- "What evidence do I have for clause 6?"
- "Prepare the AI risk register."
- An `aims.yaml` file is present.

## When NOT to use

- A certification decision or audit opinion.
- EU AI Act risk classification: use eu-ai-act-classification-dossier.
- NIST AI RMF questionnaires: use nist-ai-rmf-control-map.
- SOC 2 trust criteria: use soc2-evidence-map.
- Team rules for AI-assisted coding: use ai-usage-policy-provenance.

## Procedure

1. Collect context, interested parties and AI systems into `aims.yaml` ([references/aims-yaml.md](references/aims-yaml.md)).
2. Check the file for gaps (top-level sections; report `file:line: RULE message`, line of the section or 1):
   - SK055-R01: `scope.boundaries` empty.
   - SK055-R02: `policy.management_commitment` empty.
   - SK055-R03: `ai_systems` has no list entry.
   - SK055-R04: `risk_assessment` has no content.
   - SK055-R06: `review.plan` empty.
3. Draft the scope and the AI policy from the file, using the clause headings in `references/aims-yaml.md`.
4. List evidence the team already has next to each clause; mark clauses with no evidence as gaps.
5. Propose an owner and a review date for every gap.
6. Cite the verification date and remind the user this is not certification advice.

## Limits

No audit, no certification and no text of the standard: only structure and own summaries.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
