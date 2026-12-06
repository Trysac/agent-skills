---
name: eaa-wcag-conformance-report
description: "Audit HTML and templates against WCAG 2.2 AA and produce a per-criterion conformance report plus an accessibility statement draft for the European Accessibility Act. Not legal advice. Use when preparing an EU release that falls under the EAA."
---

# EAA and WCAG 2.2 AA conformance report

Audit HTML and templates against WCAG 2.2 AA and produce a per-criterion report plus an accessibility statement draft for the European Accessibility Act. Not legal advice; regulation last verified 2026-12-03 (re-check before each delivery). This skill never certifies conformity: it lists what eight heuristic checks found and what a human must still review.

## When to use

- "Make a WCAG or EAA conformance report."
- "Prepare the accessibility statement."
- "Review these HTML, Vue, Svelte, Razor or Jinja templates before an EU launch."

## When NOT to use

- A full conformance claim from a static read: many criteria need manual and assistive technology testing.
- Native mobile apps: use android-compose-review, swiftui-ios-review or flutter-app-review.
- Translation readiness: use i18n-extraction-audit.
- Legal advice on EAA scope.
- Runtime audits of a live site: use a browser audit tool.

## Procedure

1. Find the static templates: `.html .htm .vue .svelte .cshtml .j2 .erb`.
2. Read them line by line and apply the eight rules in [references/rules.md](references/rules.md). Tags split over several lines need a manual read.
3. Review each finding in context and propose the minimum fix.
4. Walk the manual list in `references/rules.md` (keyboard, focus, screen reader, zoom, contrast, forms, targets).
5. Write the report: per criterion one of fail, pass (automated checks only), manual review required, not tested.
6. Write a statement draft with date, scope and limitations, and the line "Not legal advice."

## Limits

No legal advice, no certification, no real screen readers, no contrast on compiled CSS, no browsers. A pass means only that the line checks found nothing.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
