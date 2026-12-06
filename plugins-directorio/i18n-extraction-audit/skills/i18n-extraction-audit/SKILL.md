---
name: i18n-extraction-audit
description: "Audit i18n readiness: hardcoded UI strings, concatenation, manual plurals, fixed date and currency formats, and missing or mismatched translation keys. Use when preparing an app for translation or before sending strings to translators."
---

# i18n extraction audit

Find what must be extracted or rewritten before translation. Claude reads source files and never runs them. Use on your own code only.

## When to use

- "Prepare the app for internationalization" or "find hardcoded texts."
- "Plurals or dates look wrong in another language."
- "Before paying a translator for a batch of strings."

## When NOT to use

- Translating the strings: the audit finds extraction problems only.
- Accessibility of the UI: use eaa-wcag-conformance-report.
- Right-to-left layout and visual QA: check in the running app.
- Combined accessibility and localization launches: use a11y-i18n-pack.
- Store listing text limits: use mobile-store-release-gate.

## Procedure

1. Detect the framework and where translations live (JSON, PO, ARB, `.strings`).
2. Read the source files line by line. Skip comment lines (starting with `//`, `/*`, `*`, `#`, `<!--`) and any line containing `i18n-ignore`.
3. Apply rules R01 to R05 from [references/rules.md](references/rules.md). R06 to R08 (comparing catalogs across languages) are done by reading the translation files: missing keys, extra keys and mismatched placeholders between locales.
4. Group findings (`file:line: RULE message`) by component.
5. Propose a stable key and an ICU MessageFormat rewrite for each finding.
6. Report a prioritised extraction plan.

## Limits

Line-based heuristics; review every finding.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
