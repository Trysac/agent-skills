---
name: swiftui-ios-review
description: "Review SwiftUI and iOS code: property wrappers and state, Swift 6 concurrency (MainActor, Sendable), view body performance and list identity. Use when reviewing .swift views and view models."
---

# SwiftUI iOS review

Review SwiftUI and iOS code before delivery: property wrappers and state, Swift 6 concurrency (MainActor, Sendable), view body performance and list identity. Claude reads the `.swift` views and view models; nothing is compiled or run.

## When to use

- Reviewing `.swift` views and view models.
- Suspected state bugs, main-thread isolation problems or slow lists.

## When NOT to use

- UIKit-only code: the rules target SwiftUI.
- App Store submission checks: use mobile-store-release-gate.
- Android or Flutter apps: use android-compose-review or flutter-app-review.
- Runtime profiling: use Instruments.
- Compiler-verified concurrency: these checks are heuristics; enable strict concurrency in the compiler to confirm.

## Procedure

1. Identify views, view models and actors (`struct ...: View`, `ObservableObject`, `@MainActor`).
2. Apply the rules in [references/rules.md](references/rules.md) line by line: ignore comments (including block comments) and string contents.
3. Verify each finding by reading the code; discard false positives and say why.
4. Propose the smallest correction for each confirmed finding (before and after examples in `references/rules.md`).
5. Check actor isolation of every model the views observe.
6. Report findings by severity: errors, then warnings, then info, as `file:line: RULE message`.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
