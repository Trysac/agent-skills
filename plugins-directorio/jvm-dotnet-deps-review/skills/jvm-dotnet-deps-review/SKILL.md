---
name: jvm-dotnet-deps-review
description: "Review Maven, Gradle and NuGet dependency files: floating versions, untrusted or HTTP repositories, typosquatting-like names, missing checksums and license hints, producing a risk report. Use when auditing JVM or .NET dependencies."
---

# JVM and .NET dependencies review

Offline review of Maven, Gradle and NuGet dependency files for floating versions, SNAPSHOTs in releases, plain HTTP repositories, suspicious names and missing integrity data. Claude reads the declared files; it has no CVE data and does not resolve the dependency tree.

## When to use

- "Review the dependencies in my pom.xml or build.gradle."
- "Are there floating versions in Gradle?"
- "Check our manifests for HTTP repositories or SNAPSHOT versions before release."
- "Look at the NuGet package references for risky versions or sources."

## When NOT to use

- Go modules: use go-deps-review.
- Known vulnerabilities: run a vulnerability scanner.
- Transitive dependencies that only appear after resolution.
- Planning a framework upgrade: use spring-boot-2to3-migration or dotnet-framework-to-net8-migration.
- Confirming that a package name is real: use hallucinated-dependency-check.

## Procedure

1. Detect manifests: `pom.xml`, `build.gradle`, `build.gradle.kts`, `*.csproj`, `packages.config`, `nuget.config`.
2. Apply the rules in [references/rules.md](references/rules.md). R01, R02 and R06 have precise detection for Maven and Gradle; the NuGet equivalents and the name and checksum checks are judgement-based.
3. Present a concise risk summary ordered by file and line: `file:line: RULE message`.
4. Give remediation guidance from the rules file.

## Limits

Declared files only. A clean result does not mean the dependencies are safe.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
