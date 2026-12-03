---
name: skill-trigger-writer
description: "Write and test the description of a skill so agents pick it: action-verb formula under 250 characters, a Use when clause, positive and negative trigger phrases, and a lexical-overlap pre-check by hand. Claude drafts and scores from written rules. Use when a skill never gets invoked or a description is vague or too long."
---

# Skill Trigger Writer

A skill only helps if the agent picks it. The pick is made from the `name` and `description` alone, so the description is the part to get right. Claude drafts the description and scores trigger phrases with written rules; no program is run.

## When to use

- "My skill never gets invoked."
- "Write a description for this skill."
- "Is this description too vague or too long?"
- "Test whether these phrases would trigger my skill."

## Procedure

1. Read the skill's SKILL.md frontmatter and "When to use" section.
2. Draft the description with the formula in [references/description-formula.md](references/description-formula.md): action verb, object, 2 to 3 capabilities, then a `Use when` clause. Stay under 250 characters.
3. Write 4 positive phrases (real user wording) and 3 negative phrases (nearby tasks that must NOT trigger). The cases file format (`tests/triggers.yaml` in the skill folder, written only if the user asks) is in [references/cases-format.md](references/cases-format.md).
4. Check the description rules R01 to R03 and R06, and score each phrase by lexical overlap with the description, using [references/scoring.md](references/scoring.md). Show one line per case (`ok` or `FAIL`, expectation, score, phrase) and a summary.
5. Fix the description, not the cases, unless a case is unrealistic. Repeat until clean.
6. Confirm in the real agent: paste each positive phrase into a fresh session and see if the skill loads. The score is only a pre-check.

## Rules checked

| Rule | Flags |
|---|---|
| R01 | description longer than 250 characters |
| R02 | does not start with an action verb |
| R03 | no `Use when` clause |
| R04 | positive phrase shares no terms with the description (or scores under 30) |
| R05 | negative phrase overlaps the description too much (score 50 or more) |
| R06 | generic wording such as "helps with" |

## Accuracy

The score is lexical overlap, not a model of the router. It can pass a description that real agents ignore and fail one that works. Treat it as a smoke test and always confirm in the real agent.

## Limits

Does not call any model, does not edit your SKILL.md unless asked, does not guarantee activation.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
