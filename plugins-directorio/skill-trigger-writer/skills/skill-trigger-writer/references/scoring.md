# Lexical overlap scoring and rule details

Use this to pre-check a description against trigger phrases. It is a smoke test, not a model of the agent's router.

## Description rules

- R01: description longer than 250 characters.
- R02: the first word (lowercased, letters only) is not an action verb. Verbs accepted: write, review, measure, generate, convert, check, find, build, create, audit, analyze, analyse, summarize, summarise, extract, format, validate, test, plan, design, draft, score, compare, trim, list, explain, run, scan, fix, refactor, translate, rank, detect, report.
- R03: no "Use when" clause: none of `use when`, `use whenever`, `use before`, `use after`, `use if`, `use to` (optionally with `this` / `the` / `skill` between), or `when the user`.
- R06: generic wording: `help with`, `helps with`, `helps you with`, `assist with`, `assists with`, `general-purpose`, `various tasks`, `and more`.

## Terms

Lowercase the text, replace every character other than a-z, 0-9 and space by a space, split on spaces. Drop words shorter than 3 characters and these stop words: the and for with from that this into your you are use when about have has its not but all any can our out one two how what who why. Strip a trailing `s` from words longer than 3 letters that do not end in `ss`.

## Scoring a phrase

score = round(100 x (number of the phrase's terms that also appear among the description's terms) / (number of the phrase's terms)). A phrase with no terms scores 0.

- Positive case (`expect: activate`): FAIL (R04) when no term overlaps or the score is below 30.
- Negative case (`expect: no`): FAIL (R05) when the score is 50 or more.

Report one line per case: `ok` or `FAIL R04/R05`, the expectation, the score and the phrase; then `cases passed N/M` and the note that this is a lexical-overlap heuristic to be confirmed in the real agent.
