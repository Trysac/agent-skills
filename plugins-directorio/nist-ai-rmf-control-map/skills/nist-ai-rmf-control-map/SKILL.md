---
name: nist-ai-rmf-control-map
description: "Map an AI project to the NIST AI RMF functions (Govern, Map, Measure, Manage) with controls and repo evidence, and list gaps. Not legal advice. Use when mapping a project to the NIST AI RMF or answering a customer's AI questionnaire."
---

# NIST AI RMF control map

Map an AI project to the NIST AI RMF functions (Govern, Map, Measure, Manage) with controls and repo evidence, and list gaps. Not legal advice. Framework data last verified 2026-12-03; re-check before each delivery. This is a self-assessment aid, never a certification; a human reviews every mapping.

## When to use

- "Map this project to the NIST AI RMF."
- "Which Govern controls am I missing?"
- "A US customer sent an AI questionnaire."
- The repo has an `ai-project.yaml`.

## When NOT to use

- Legal compliance determinations.
- EU AI Act obligations: use eu-ai-act-classification-dossier.
- Certifiable management system documentation: use iso42001-evidence-pack.
- Detailed agent threat modelling: use agent-threat-model.
- Framework revisions newer than the verification date: check the current publication first.

## Procedure

1. Ask for `ai-project.yaml` (project, governance.owner, context.intended_use, risks, metrics, incident_response, monitoring).
2. A key counts as present when it has a non-empty value or any child value or list item. Report gaps as `file:line: RULE message` (line of the top-level key, or 1):
   - SK057-R01: `governance.owner` absent: no governance owner declared.
   - SK057-R02: `context.intended_use` absent.
   - SK057-R03: `risks` absent.
   - SK057-R04: `metrics` absent.
   - SK057-R05: `incident_response` absent.
   - SK057-R06: `monitoring` absent.
3. Place each gap under Govern, Map, Measure or Manage using [references/rules.md](references/rules.md).
4. For each gap propose the minimum control from the same file.
5. Draft questionnaire answers from covered controls only; mark the rest as planned.
6. Always cite the verification date and "Not legal advice."

## Limits

Only six structural checks; category labels are indicative.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
