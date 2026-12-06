---
name: java21-modernize
description: "Modernize Java 8, 11 and 17 code to Java 21+ safely: records, sealed types, pattern matching, switch expressions and virtual threads, flagging semantic risks before changing code. Use when upgrading a Java codebase to Java 21 or reviewing modernization changes."
---

# Java 21 modernize

Modernize Java 8, 11 and 17 code to Java 21+ safely: boilerplate syntax is upgraded while semantic traps (JPA entities, carrier thread pinning, inheritance constraints) are flagged before any code changes. Claude reads the code and applies small batches; the user compiles and runs tests.

## When to use

- "Modernize this Java class or module to Java 17 or 21."
- Immutable DTOs with manual getters, `equals` and `hashCode`.
- Chains of `instanceof` followed by casts.
- `switch` statements with `break;` or fixed thread pools with blocking I/O.

## When NOT to use

- Upgrading Spring Boot 2 to 3 with the JDK: use spring-boot-2to3-migration.
- Spring pitfalls in already modern code: use spring-boot3-review.
- Virtual thread pinning and other concurrency beyond the upgrade: use concurrency-review.
- Codebases with no tests: pin behaviour first with characterization-tests.
- Kotlin on the JVM: use kotlin-server.

## Procedure

1. Detect the target Java version in `pom.xml`, `build.gradle` or the `--release` setting.
2. Scan each `.java` file for the candidates in [references/rules.md](references/rules.md) (SK034-R01 to R08).
3. Classify each: `safe` (R01, R02, R03, R08), `review` (R04, R05), `unsafe` (R06, R07).
4. Apply safe changes in small batches; the user compiles and runs tests after each batch.
5. For review and unsafe findings explain the semantic hazard and ask for an explicit decision.
6. Summarize with a before and after report. Format: `file:line: RULE [safety: x] message`.

## Limits

Pattern based; each candidate must be confirmed in context.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
