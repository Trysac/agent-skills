---
name: flutter-app-review
description: "Review Flutter code for widget composition, setState scope, lazy lists, controller disposal, async context safety and Semantics. Use when reviewing Flutter widgets and State classes in Dart."
---

# Flutter app review

Review Flutter widgets and `State` classes against concrete criteria and report findings with a fix. Claude reads Dart files; it never runs Flutter. Use only on your own code.

## When to use

- "Review this widget."
- "A list is slow or drops frames."
- "Review this State class and its dispose."
- "Accessibility audit of one screen."

## When NOT to use

- Native Android or iOS code: use android-compose-review or swiftui-ios-review.
- Store submission checks: use mobile-store-release-gate.
- Dart outside Flutter apps (servers, CLIs).
- Runtime jank profiling: use Flutter DevTools.
- Translation readiness: use i18n-extraction-audit.

## Procedure

1. List the widgets and `State` classes in the target `.dart` files. Ignore strings and comments.
2. Apply the rules in [references/rules.md](references/rules.md) (SK071-R01 to R08). R01, R03, R04 and R06 follow concrete patterns; R02, R05, R07 and R08 need manual reading.
3. Verify every high finding by reading the code; patterns over-report.
4. Propose minimal changes: `ListView.builder`, `dispose`, `mounted`, `Semantics`.
5. Check the accessibility of every control by hand.
6. Deliver a prioritised report, errors first, as `file:line: RULE message`.

## Limits

Static and line based; no runtime analysis.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
