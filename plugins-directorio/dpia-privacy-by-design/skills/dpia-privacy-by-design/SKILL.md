---
name: dpia-privacy-by-design
description: "Draft a data protection impact assessment (GDPR, Peru Law 29733) from a processing description: purpose, lawful basis, risks, measures and residual risk. Not legal advice. Use when a data flow needs a DPIA or a privacy-by-design write-up."
---

# DPIA and privacy by design

Draft a data protection impact assessment (GDPR Article 35 and Peru Law 29733) from a processing description. Not legal advice. Regulation rules last verified on 2026-12-03; re-check before each delivery. This skill never certifies conformity and a human reviews the result.

## When to use

- "I need a DPIA for this flow." or "Do I need an impact assessment?"
- "Write privacy by design for module X."
- "Processing record under Law 29733."
- A `processing.yaml` file is present.

## When NOT to use

- A legal determination of lawful basis: the draft supports a privacy officer.
- Finding personal data leaking into application logs: use pii-in-logs-review.
- Classifying an AI system under the EU AI Act: use eu-ai-act-classification-dossier.
- Jurisdictions other than the GDPR and Peru Law 29733.
- A processing activity with no written description of data, purpose and recipients: write that first.

## Procedure

1. Ask for `processing.yaml` with `purpose`, `data`, `subjects`, `recipients`, `retention`, `transfers`, and where relevant `lawful_basis`, `safeguards`, `special_categories`, `automated_decision`, `human_review`, `large_scale`.
2. Pre-check, reporting `file:line: RULE message` (line of the key, or 1 if absent):
   - SK053-R01: purpose missing.
   - SK053-R02: no lawful basis stated.
   - SK053-R03: special category data (data or special_categories mention health, biometric, genetic, religion, politic, ethnic, racial, trade union, sexual, criminal) without `safeguards`.
   - SK053-R05: retention without a period.
   - SK053-R06: `automated_decision` is true or yes without `human_review` true or yes.
3. Decide whether a DPIA is indicated using [references/dpia-template.md](references/dpia-template.md): yes when any of special category data, automated decisions with significant effects, large scale processing, or children or vulnerable subjects applies. Print `needs-dpia: yes` or `no`.
4. Fill the template section by section.
5. Rate each risk: likelihood 1 to 3 times impact 1 to 3 gives a score (1-2 low, 3-4 medium, 6-9 high). Show the multiplication. Assign a measure and an owner, re-rate after the measure and give the residual risk.
6. Close with "Not legal advice. Human review required." and the verification date.

## Limits

Out of scope: prior consultation with the supervisory authority and legal advice.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
