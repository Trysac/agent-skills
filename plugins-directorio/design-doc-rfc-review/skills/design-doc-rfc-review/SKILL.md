---
name: design-doc-rfc-review
description: "Review a design doc or RFC in Markdown: alternatives, risks, migration and rollback plan, success criteria, open questions and ownership, with gaps reported by section. Use when reviewing a design doc or RFC before it is approved."
---

# Design doc and RFC review

Review a design doc or RFC written in Markdown (`design.md`, `rfc-*.md`, `docs/rfcs/`) and list what is missing. Claude reads the document; approval stays with the owners. Use only on your own documents.

## When to use

- "Review this design doc."
- "What is missing from this RFC?"
- "Are alternatives, migration and rollback covered?"

## When NOT to use

- Reviewing code that implements the design: use the stack review skill.
- Turning product requirements into testable stories: use prd-acceptance-criteria-verifiable.
- Infrastructure architecture against cloud pillars: use well-architected-iac-review.
- Documents not in Markdown.
- Making the decision itself.

## Procedure

1. Read the whole document. Ignore text inside code fences when classifying headings and bullets.
2. Classify each heading (case-insensitive, first match wins in the order below) using [references/rules.md](references/rules.md).
3. Apply rules SK062-R01 to R07 and report `file:line: RULE message`.
4. Question each rejected alternative and its reason (R03, manual).
5. Check that every success criterion has a number and a time window.
6. Propose wording for each gap.
7. Give a verdict: ready, ready with changes, or not ready.

## Limits

Technical correctness of the design is out of scope; the review checks structure and completeness.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
