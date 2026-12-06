# Overlap rules

## SK025-R04 duplicate skill name
`file:line: SK025-R04 duplicate skill name N also in other:line`.

## SK025-R01 overlapping description
For each pair of skills:
1. Lower-case each description and split on any run of characters other than a-z and 0-9.
2. Keep words longer than 2 characters, excluding the, and, for, with. Treat each side as a set (duplicates count once).
3. intersection = words in both sets; union = words in either set.
4. score = intersection / union. Report when score >= 0.60: `file:line: SK025-R01 overlapping description (score 0.NN) with other:line`.

### Worked example
A: "Review pull requests for security issues and style." B: "Review pull requests for style and security problems."
A set: review, pull, requests, security, issues, style (6). B set: review, pull, requests, style, security, problems (6).
Intersection: review, pull, requests, security, style = 5. Union = 6 + 6 - 5 = 7. Score = 5 / 7 = 0.71, so it is reported.

## Checklist
- Confirm all skill directories to inspect.
- Same `name:` in two skills (R04).
- High word overlap in `description:` (R01).

## Resolution options
1. Narrow the description: add file extensions, framework names or explicit "Use when" boundaries.
2. Merge skills: combine complementary checklists and remove the duplicate.
3. Remove the shadowed copy when the same skill is installed twice.
