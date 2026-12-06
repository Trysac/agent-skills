# Dependency rules

## SK008-R01 floating dependency version
- Maven: a `<dependency>` whose `<version>` is missing, `LATEST`, `RELEASE`, or contains `+` or `*` (also open ranges such as `[1.0,2.0)`). A missing version is acceptable only when a managed BOM supplies it; say so.
- Gradle: a coordinate `group:artifact:version` in `implementation`, `api`, `compileOnly`, `runtimeOnly` or `testImplementation` with version `LATEST`, `RELEASE`, `+`, `1.+` or `*`.
- NuGet: a `Version` attribute with `*` or an open range in a `PackageReference`.
- Risk: builds are non-reproducible and pull unreviewed releases. Fix: pin exact versions (for example `33.0.0-jre`).

## SK008-R02 repository over plain HTTP
- A repository URL starting with `http://` in Maven, Gradle or `nuget.config`. Risk: tampering during downloads. Fix: `https://`.

## SK008-R06 SNAPSHOT in a release build
- A project whose own version does not end in `-SNAPSHOT` (top-level `<version>` outside `<parent>`, or `version =` in Gradle) that depends on a `-SNAPSHOT` artifact. Risk: mutable artifacts break reproducibility. Fix: an immutable release version.

## Judgement checks (report as notes, not proven findings)
- Names resembling a popular artifact with one letter changed, or untrusted repository hosts.
- No dependency verification (Gradle verification metadata, Maven checksum policy, NuGet lock files).
- License hints from artifact names (triage only).
