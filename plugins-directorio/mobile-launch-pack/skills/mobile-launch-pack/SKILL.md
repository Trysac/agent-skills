---
name: mobile-launch-pack
description: "Routes mobile app work: reviews Compose, SwiftUI or Flutter code, then runs a store release gate for privacy, permissions and metadata. Use when a mobile app is about to be submitted to the App Store or Google Play."
---

# Mobile launch pack

Routes mobile app work: a platform code review, then the store release gate. It does not replace those skills and never contacts the stores. Claude reads file names and a few text markers; nothing is compiled or run.

## When to use

- "My mobile app is about to be reviewed or submitted."
- "Review my Android, iOS or Flutter app and run the store checks."

## When NOT to use

- Web releases: use a11y-i18n-pack or web-perf-budget-review.
- Only the store gate: use mobile-store-release-gate directly.
- Only a code review of one platform: use android-compose-review, swiftui-ios-review or flutter-app-review.
- Submitting the build.
- Mobile backend services: use the backend review skill for that stack.

## Procedure

1. Detect platforms from project files (skip `.git`, `build`, `Pods`, `.build`, `DerivedData`, `node_modules`):
   - flutter: a `pubspec.yaml` that contains `sdk: flutter`. A Flutter project keeps `android/` and `ios/` folders; review it as flutter only.
   - android (non-Flutter): an `AndroidManifest.xml`, or a `build.gradle(.kts)` applying `com.android.application` or `com.android.library`.
   - ios (non-Flutter): an `.xcodeproj` or `.xcworkspace` folder, or a `.swift` file starting with `import SwiftUI`.
   - none: stop and tell the user no mobile platform was found.
2. For each detected platform run only that platform's review: android uses android-compose-review, ios uses swiftui-ios-review, flutter uses flutter-app-review. If a skill is not installed, say so and skip it. Never invoke a skill for a platform that was not detected.
3. Run mobile-store-release-gate on the project with the platform mapping: android to android, ios to ios, flutter to both, android plus ios to both.
4. From the manifests and code, list the permissions, SDKs and data collected, and pass that list to the gate.
5. Report store blockers separately from non-blocking improvements, then give a submission checklist.

## Limits

Detection uses file names and a few markers. This skill gives no consolidated verdict; each component skill reports its own findings.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
