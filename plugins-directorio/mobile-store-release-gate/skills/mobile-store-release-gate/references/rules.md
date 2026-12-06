# Store gate rules (SK070)

| Id | Platform | Check |
|---|---|---|
| R01 | iOS | Each `NS*UsageDescription` string in `Info.plist` is shorter than 15 characters or is only a generic word (please, permission, access, camera, location, microphone). Write the purpose the user sees. |
| R02 | iOS | `PrivacyInfo.xcprivacy` is missing while `Info.plist` exists; or Swift code uses `UserDefaults` without `NSPrivacyAccessedAPICategoryUserDefaults`, or `systemUptime` without `NSPrivacyAccessedAPICategorySystemBootTime`, in the privacy manifest. |
| R03 | both | `NSAllowsArbitraryLoads` is true in `Info.plist`, or `usesCleartextTraffic="true"` in the manifest. Use HTTPS. |
| R04 | Android | An `activity`, `activity-alias`, `service`, `receiver` or `provider` with an `<intent-filter>` and no `android:exported`. Declare it explicitly. |
| R05 | Android | A sensitive permission (`ACCESS_BACKGROUND_LOCATION`, `READ_SMS`, `RECEIVE_SMS`, `SEND_SMS`, `MANAGE_EXTERNAL_STORAGE`, `READ_CALL_LOG`) with no XML comment in the manifest naming it. Write the justification next to the permission. |
| R06 | Android | `android:targetSdkVersion` (manifest) or `targetSdk` (Gradle) is below the confirmed `minTargetSdk`. |
| R07 | both | A store text is longer than its limit: title and subtitle for iOS; title and `shortDescription` for Android. Count characters. |
| R08 | both | `store-metadata.json` is missing, has no `privacyPolicyUrl`, or has no `dataDeclaration`. |

Limits are data: keep their date and source current. The gate does not open the privacy URL.
