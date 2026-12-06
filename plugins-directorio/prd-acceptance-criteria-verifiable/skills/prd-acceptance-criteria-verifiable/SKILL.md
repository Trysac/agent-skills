---
name: prd-acceptance-criteria-verifiable
description: "Convert a PRD into user stories with Given/When/Then acceptance criteria, flagging vague terms and untestable requirements; each criterion is checked for an observable outcome. Use when turning a PRD into user stories or checking that requirements are testable."
---

# PRD to verifiable acceptance criteria

Convert a PRD into user stories with Given/When/Then acceptance criteria, flagging vague terms and untestable requirements. Claude reads the PRD; it never invents a figure.

## When to use

- "Turn this PRD into user stories."
- "Write acceptance criteria" or "are these requirements testable?"
- "Find ambiguity in this specification."

## When NOT to use

- Writing the automated tests for the criteria: use the test framework of your stack.
- Reviewing technical design: use design-doc-rfc-review.
- Prioritizing features or estimating effort.
- Accessibility acceptance criteria in depth: use eaa-wcag-conformance-report.
- Analytics events for a feature: use analytics-tracking-plan.

## Procedure

1. Read the PRD (`prd.md`, `requirements.md`) and its context.
2. Find vague terms (SK065-R01): in body lines (skip code fences, headings, quotes and tables), flag a vague term from the list in [references/rules.md](references/rules.md) when no word within four words on either side starts with a digit. Report `file:line: SK065-R01 vague term X without a figure`.
3. Ask the user for a measurable figure for every vague term; never invent one.
4. Write each story with the template in `references/rules.md`: a precondition (Given), one action (When), an observable result (Then).
5. Review each criterion with the checklist in `references/rules.md`.
6. Add an error scenario per story.
7. Deliver the stories in Markdown and a list of open questions for everything the PRD does not define.

## Limits

The vague-term list is finite; read for other ambiguity too.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
