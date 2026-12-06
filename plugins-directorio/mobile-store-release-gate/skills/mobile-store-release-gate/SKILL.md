---
name: mobile-store-release-gate
description: "Pre-submission gate for the App Store and Google Play: privacy manifest, permission strings, manifest flags, listing metadata limits and policy checklist. Not legal advice. Use when a mobile build is about to be submitted to a store."
---

# Mobile store release gate

Run before uploading a build to App Store Connect or Play Console. Claude reads local project files only: it does not sign, upload, read certificates or secrets, open the privacy URL or contact the network, and it cannot guarantee approval. Not legal advice.

## When to use

- "Run the pre-submission checks for the App Store and Google Play."
- "Check my permission strings, privacy manifest and store listing limits."
- "Is my build ready to submit?"

## When NOT to use

- Code review of the app itself: use android-compose-review, swiftui-ios-review or flutter-app-review.
- Guaranteed store approval: reviewers apply policies that change.
- Uploading or submitting the build.
- Web releases: use deploy-plan-rollback.
- A full launch across code, accessibility and store: use mobile-launch-pack.

## Procedure

1. Choose the platform: ios, android or both.
2. Locate `Info.plist`, `PrivacyInfo.xcprivacy`, `AndroidManifest.xml`, `build.gradle(.kts)`, `store-metadata.json` (skip hidden folders, `Pods`, `build`, `DerivedData`, `Packages`, `node_modules`).
3. Get the store limits from the user: `minTargetSdk` and the listing limits (iOS title and subtitle; Android title and short description). Ask the user to confirm them against the current store pages and record the date; never rely on remembered values.
4. Apply rules SK070-R01 to R08 from [references/rules.md](references/rules.md). Report `file:1: RULE message`.
5. Cross-check each declared permission with the APIs used in the code.
6. Check by hand what text cannot show: account deletion, purchases, content policy and data safety answers.
7. Fix and re-check until no finding remains; report the result with the date of the policy data used.

## Limits

Text analysis, not a compiler or store validator. Policy values change between submissions.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
