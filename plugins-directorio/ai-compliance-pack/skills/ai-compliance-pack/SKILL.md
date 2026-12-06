---
name: ai-compliance-pack
description: "Orchestrates AI compliance work from one shared system profile: EU AI Act classification, DPIA, AI-BOM and system card, ISO 42001 evidence and team AI usage policy. Use when preparing an AI product for an audit or enterprise sale."
---

# AI compliance pack

Orchestrates AI compliance work around one shared system profile. Not legal advice: every report produced must say so. Use it on your own systems only. Claude reads files and writes nothing unless asked.

## When to use

- "Prepare AI compliance for this system."
- "Answer this customer AI questionnaire."
- "Run a review before an audit."

## When NOT to use

- Legal advice or a final determination: the pack collects evidence; counsel decides.
- One framework only: call eu-ai-act-classification-dossier, dpia-privacy-by-design or iso42001-evidence-pack directly.
- SOC 2 preparation: use soc2-evidence-map. NIST AI RMF questionnaires: use nist-ai-rmf-control-map.
- No system profile yet: write it first (step 1).

## Procedure

1. Build the system profile using [references/system-profile.md](references/system-profile.md). Ask the user for each missing value; never invent one.
2. Check the profile before going on. Stop and fix every finding:
   - Required fields, none empty: `name purpose users models data personal_data vendors country eu_market role owner review_date`.
   - Contradiction: `personal_data` is `no` but `data` mentions personal, email, customer, patient or employee.
   - Contradiction: `vendors` is `none` but `models` mention api, hosted or saas.
3. Route to the component skills in this order, always passing the same profile:
   1. `ai-bom-system-card` for the inventory the others reuse.
   2. `eu-ai-act-classification-dossier` for role and risk level.
   3. `dpia-privacy-by-design` only when `personal_data` is yes; reuse data and vendors from the inventory.
   4. `iso42001-evidence-pack` for policy, scope and management-system evidence.
   5. `ai-usage-policy-provenance` for the team policy.
   If a component is not installed, say so and skip it.
4. Cross-check the deliverables: role, data and vendors must agree across all of them. List every mismatch.
5. Write one consolidated report: system profile, classification verdict, obligations and evidence matrix (exists, partial, missing), privacy risks and measures, inventory summary, contradictions, closing plan with owners, and the notice that this is not legal advice.

## Output

Findings as `<file>: <message>`, or `<file>: profile ok`, then the consolidated report.

## Limits

Checks that fields are filled and that a few fields agree; does not judge legal merit.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
