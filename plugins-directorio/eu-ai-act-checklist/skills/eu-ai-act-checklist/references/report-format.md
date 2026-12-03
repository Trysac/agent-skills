# Report format

Present the report as a Markdown checklist (add the optional JSON form only if the user asks for machine-readable output: keys `category`, `disclaimer`, `notes`, `obligations[]` with `id`, `article`, `title`, `applies_from`).

Markdown layout:

```
This is not legal advice. Technical aid based on Regulation (EU) 2024/1689 as amended by
Regulation (EU) 2026/1744 (dates verified against EUR-Lex on 2026-12-01); check later amendments.

# EU AI Act Assessment: <Prohibited | High Risk | Limited | Minimal>

## Notes
- <transitional rule or caveat, when any>

## Obligations
- [ ] Art. N: <obligation> (from YYYY-MM-DD)
```

Sort obligations by article number, then by sub-paragraph, then by id. Omit "Notes" when there are none.

Categories: `prohibited` (stop: only Art. 5 is listed), `high_risk`, `limited` (an Art. 50 transparency duty applies), `minimal` (Art. 4 only).

When you present the report to the user, keep the first line (the notice and verification date) and add the open points the user could not answer.
