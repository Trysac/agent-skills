---
name: android-compose-review
description: "Review Jetpack Compose code for recomposition, state hoisting, side effects, lifecycle-aware collection, lazy lists and accessibility. Use when reviewing Compose composables and ViewModels in .kt files."
---

# Android Jetpack Compose review

Review Jetpack Compose sources with a fixed checklist of eight rules. The checks are heuristic: Claude reads the code and confirms each candidate in context. Use only on code you own or may review.

## When to use

- "Review this Compose screen."
- "My UI flickers or recomposes without stopping."
- "My LazyColumn is slow."
- "Review this ViewModel and its state."

## When NOT to use

- XML View-based Android UI.
- Kotlin server code: use kotlin-server.
- Store submission checks: use mobile-store-release-gate.
- iOS or Flutter apps: use swiftui-ios-review or flutter-app-review.
- Runtime profiling: use Android Studio profilers or Macrobenchmark.

## Procedure

1. List the composables (`@Composable` functions) and ViewModels in the `.kt` files under review. Ignore imports, comments and string contents.
2. Apply the eight rules in [references/rules.md](references/rules.md) to each composable.
3. Read the context of each candidate before confirming it; patterns over-report.
4. Propose minimal changes (`remember`, `key`, `@Immutable`, hoisting state, `LaunchedEffect`).
5. Check accessibility of every interactive element.
6. Deliver a prioritized report: errors first, then warnings, then info. Format `file:line: RULE message. Fix: ...`.

## Rules covered

SK068-R01 `mutableStateOf` without `remember`; R02 unstable `List`/`Map`/`Set` parameter; R03 lazy `items` without `key`; R04 `collectAsState`; R05 effect work in the body; R06 public composable without `Modifier`; R07 missing `contentDescription`; R08 `clickable` under 48.dp.

## Limits

Static review. No compilation or runtime measurement.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
