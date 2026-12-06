---
name: skill-overlap-detector
description: "Detect installed skills that overlap or contradict: duplicate triggers, near-identical descriptions and opposing instructions, with shown similarity arithmetic. Use when many skills are installed or the agent picks the wrong one."
---

# Skill overlap detector

Find installed skills that overlap or conflict: duplicate names, near-identical descriptions and opposing instructions. Claude reads each `SKILL.md` frontmatter and computes the word-overlap score by hand, showing the arithmetic.

## When to use

- "Do my installed skills overlap with each other?"
- "I have two code review skills, which one is redundant?"
- "Find contradictory instructions across my skills."
- "Clean up my installed skills folder."

## When NOT to use

- Fixing a single skill that never triggers: use skill-trigger-writer.
- Ranking skills by context cost: use skill-context-budget.
- Security review of a downloaded skill: use skill-supply-guard.
- Overlap phrased in very different words: the score compares words, so read such pairs by hand.
- Deciding which skill wins at runtime: this reports overlaps; resolving them means editing descriptions.

## Procedure

1. Locate the installed skill directories (project-level and user-level) and list every `SKILL.md`. With fewer than two, there is nothing to compare.
2. From each frontmatter read `name` and `description` (strip surrounding quotes) and their line numbers.
3. SK025-R04: two different files with the same `name` are a duplicate skill name.
4. SK025-R01: for each pair compute the description overlap score in [references/rules.md](references/rules.md); report pairs with a score of 0.60 or more.
5. Inspect the quoted lines in both files. Also read the bodies for contradictory rules.
6. Recommend one action per pair: merge, narrow one description, or uninstall the redundant skill.
7. Apply changes only after explicit user approval, then repeat the comparison.

Report format: `file:line: RULE message`.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
