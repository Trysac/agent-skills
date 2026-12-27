---
name: a11y-i18n-pack
description: "Orchestrates frontend release readiness: i18n audit, WCAG 2.2 and European Accessibility Act report, web performance budget, ordered so fixes do not conflict. Use when preparing a site for the European market or a new language."
metadata:
  version: "1.0.0"
---

# Accessibility and i18n pack (lite orchestrator)

Runs three audits in a fixed order and settles conflicts between their fixes. It does not replace an audit with real users or legal advice.

## When to use

- Preparing a site or app for the European market.
- Localizing a site to other languages.
- A full frontend quality pass: texts, accessibility, performance.

## When NOT to use

- Native mobile apps: use mobile-launch-pack.
- Only one concern: call i18n-extraction-audit, eaa-wcag-conformance-report or web-perf-budget-review directly.
- Legal sign-off on EAA conformance: the report is a draft, not legal advice.
- Translating content: the pack audits readiness and does not translate.
- Live site monitoring: the reviews run on files and exported reports.

## Flow

1. Detect templates, UI framework and translation files:
   `sh scripts/list-templates.sh <project-dir>` (path relative to this skill folder).
2. Run `i18n-extraction-audit` first. Texts must be externalized before the rest is audited.
3. Run `eaa-wcag-conformance-report` on templates whose language attributes, labels and text direction are already settled by step 2.
4. Run `web-perf-budget-review` on page weight, images and fonts, including per-language fonts.
5. Detect conflicts between fixes (for example alt text versus translated text length) and settle them with the precedence rule below.
6. Emit one report and a draft accessibility statement, filled only from data the user supplied.

## Precedence rule

When two fixes disagree: accessibility requirement first, then correct localization, then performance. A performance fix may never remove an accessible name, a language attribute or a translated label. When a conflict is settled, write it in the report: both fixes, the winner, the reason.

## Routing

Each step uses the component skill of that name. If it is not installed, tell the user which one is missing and stop that step; do not improvise its rules.

## Output

Report headings: Summary and verdict, WCAG findings by criterion and level, i18n findings by type, Proposed performance budget with current measures, Conflicts and resolution, Draft accessibility statement, Ordered fix plan, Limits.

## Limits

Static file reading only. No network, no running of analysed code. Conformance is never claimed: the verdict reflects what was checked and what was not.
