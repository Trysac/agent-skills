---
name: skill-evals
description: "Design golden-case evals for a skill or agent, write anchored rubrics, and compare the exported results of two versions to detect regressions. Claude writes the case, rubric and results files and does the comparison by reading them. Provider-neutral. Use when writing test cases for a skill or comparing two skill versions."
---

# Skill Evals

A skill without evals regresses silently. Keep a small set of golden cases, score every run against a rubric, and compare two versions before you release. Claude drafts the files and does the comparison by reading; the user runs the cases with their own harness.

## When to use

- "How do I know my new skill version is not worse?"
- "Write test cases for this skill."
- "Compare the results of v1 and v2."

## Procedure

1. List what the skill must do and what it must not do.
2. Write cases: positive (must activate), negative (must not), quality (output judged). Use the JSON Lines layout in [references/templates.md](references/templates.md) with stable ids; write the file only if the user asks.
3. Write a rubric from the template: every criterion has anchors (what 0, 0.5 and 1 look like). See [references/rubric-writing.md](references/rubric-writing.md) and [references/case-design.md](references/case-design.md).
4. The user runs each case with their own harness and exports one results file per version: one JSON line per case with id, version, output and scores (0 to 1).
5. Compare two results files by reading them, using the comparison rules in the templates reference: regression if a score drops by more than the tolerance (default 0.05), improvement if it rises by more, missing if a case or criterion has no head score. Report `verdict: regression | improved | unchanged` with the counts.
6. Read every regression line, fix, rerun. Release only when there are no regressions and nothing is missing.

## Rules of thumb

- At least one negative case per suite; activation bugs are usually false positives.
- Anchor every criterion; unanchored scores drift between judges.
- One version per results file; never mix.
- Keep ids stable so runs stay comparable.

## Limits

Comparison by reading is reliable for suites of up to a few dozen cases; for larger ones, work in batches and say so. Claude does not run the skill's cases for you and does not measure judge noise.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
