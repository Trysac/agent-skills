---
name: a11y-i18n-pack
description: "Orchestrates frontend release readiness in a fixed order: i18n extraction audit, WCAG 2.2 and European Accessibility Act conformance report, then web performance budget, so fixes do not conflict. Use when preparing a localized, accessible web frontend for release."
---

# A11y and i18n release readiness pack

Runs three audits in a fixed order and settles conflicts between their fixes. It does not replace testing with real users or legal advice. Claude reads the files; nothing is executed.

## When to use

- "Prepare this site for the European market."
- "Localize this site to other languages."
- "Do a full frontend quality pass: texts, accessibility, performance."

## When NOT to use

- Native mobile apps: use mobile-launch-pack.
- Only one concern: call i18n-extraction-audit, eaa-wcag-conformance-report or web-perf-budget-review directly.
- Legal sign-off on EAA conformance: the report is a draft, not legal advice.
- Translating content: the pack audits readiness and does not translate.
- Live site monitoring: the reviews run on files and exported reports.

## Procedure

1. Inventory the project directory by reading it (skip `node_modules`, `.git`, `dist`, `build`). Group files into:
   - templates: `.html .htm .jsx .tsx .vue .svelte`
   - translation files: `.json .po .arb .xliff .xlf`
   - locale folders named `locales`, `locale`, `i18n`, `lang`, `translations`
   Report counts per group.
2. Apply the `i18n-extraction-audit` procedure first. Texts must be externalized before the rest is audited.
3. Apply the `eaa-wcag-conformance-report` procedure on templates whose language attributes, labels and text direction are already settled by step 2.
4. Apply the `web-perf-budget-review` procedure to page weight, images and fonts, including per-language fonts.
5. Detect conflicts between fixes (for example alt text versus translated text length) and settle them with the precedence rule.
6. Emit one report and a draft accessibility statement, filled only from data the user supplied.

If a component skill is not installed, tell the user which one is missing and skip that step; do not improvise its rules.

## Precedence rule

When two fixes disagree: accessibility requirement first, then correct localization, then performance. A performance fix may never remove an accessible name, a language attribute or a translated label. For every settled conflict write: both fixes, the winner, the reason.

## Output

Headings: Summary and verdict; WCAG findings by criterion and level; i18n findings by type; Proposed performance budget with current measures; Conflicts and resolution; Draft accessibility statement; Ordered fix plan; Limits.

## Limits

Static reading of files only. Conformance is never claimed: the verdict states what was checked and what was not.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
