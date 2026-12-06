---
name: eu-ai-act-classification-dossier
description: "Classify an AI system under the EU AI Act (role, Annex III area, transparency duties) and build an evidence dossier of obligations and gaps. Not legal advice. Use when asking whether an AI system is high-risk under the EU AI Act or preparing its evidence."
---

# EU AI Act classification dossier

Classify an AI system under the EU AI Act (role, Annex III area, transparency duties) and build an evidence dossier of obligations and gaps. Not legal advice. Regulation last verified: 2026-12-03 (re-check before each delivery). This skill never claims certification or conformity; a human reviews the result with a lawyer.

## When to use

- "Is my system high-risk under the EU AI Act?"
- "Are we provider or deployer?"
- "Prepare the evidence dossier for Annex III."
- A `system.yaml` or `ai-system.md` file is present.

## When NOT to use

- A legal opinion or final classification decision.
- Personal data processing that needs a DPIA: use dpia-privacy-by-design.
- An ISO/IEC 42001 management system: use iso42001-evidence-pack.
- Listing models, datasets and providers: use ai-bom-system-card first.
- Rules newer than the verification date: check the current official text.

## Procedure

1. Ask for or create `system.yaml` with `purpose`, `role`, `users`, `data`, `automated_decisions`, and optionally `transparency_notice`.
2. Apply the keyword checks of [references/rules.md](references/rules.md) to the `purpose`, `users`, `data` and `automated_decisions` fields only (ignore comments). Report `file:line: RULE message`.
3. Walk the decision tree and the guided questions in `references/rules.md` to settle role, Annex III area and transparency duties.
4. Draft the dossier per obligation with owner, date and the linked evidence or gap.
5. Always show the notice "Not legal advice." and the verification date 2026-12-03.

## Limits

The keyword checks are heuristics, not a classification.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
