---
name: release-notes-for-stakeholders
description: "Turn a git log and ticket export into customer-facing release notes and an executive summary, grouped by impact with plain language and flagged breaking changes. Use when writing release notes or a sprint summary for customers or leadership."
---

# Release notes for stakeholders

Turn a git log and an optional ticket export into customer-facing release notes and an executive summary, in plain language with breaking changes flagged. Claude reads the files and writes text; it publishes nothing.

## When to use

- "Write the release notes."
- "Summarise this sprint for leadership."
- "Explain what changed for customers."
- Inputs: `git-log.txt` (and optionally `tickets.csv`).

## When NOT to use

- Deciding whether a change is breaking for API consumers: use api-breaking-change-policy.
- Developer-facing changelogs from commits.
- Assessing deployment risk: use pr-risk-rollback or deploy-plan-rollback.
- Delivery performance reporting: use dora-delivery-metrics-review.
- Publishing the notes.

## Procedure

1. Ask for the log (`hash|author|subject` lines) and an optional ticket CSV.
2. Group commits as New, Improved, Fixed and Breaking. Use only what the log says; invent nothing.
3. Rewrite technical entries in the customer's language, using ticket titles when present.
4. Write an executive summary that states the impact and the risks.
5. For every breaking change state the action required.
6. Remove people's names from customer notes.
7. Check the notes against the rules in [references/rules.md](references/rules.md) (SK064-R01, R03, R07) and the checklist; fix every finding before publishing. Report `file:line: RULE message`.

Layout: the template in `references/rules.md`.

## Out of scope

Computing the semantic version, writing CHANGELOG.md and publishing anywhere.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
