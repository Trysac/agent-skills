---
name: spring-boot-2to3-migration
description: "Plan and verify Spring Boot 2 to 3 migrations: javax to jakarta, Java 17, Spring Security 6, Hibernate 6 and property renames, as a phased plan with checks after each phase. Use when upgrading a Spring Boot 2 application to Spring Boot 3."
---

# Spring Boot 2 to 3 migration

Plan and verify migrations from Spring Boot 2 to 3: `javax` to `jakarta`, Java 17, Spring Security 6, Hibernate 6 and property renames, in phases with a check after each one. Claude reads and edits the project's sources and build files.

## When to use

- Migrate a Spring Boot 2.x project to 3.x.
- Replace `javax.persistence`, `javax.servlet` or `javax.validation` imports with `jakarta.*` without breaking JDK `javax.*` packages.
- Replace `WebSecurityConfigurerAdapter` or `antMatchers` with Spring Security 6 `SecurityFilterChain`.
- Upgrade a Maven (`pom.xml`) or Gradle (`build.gradle`) project from `spring-boot-starter-parent` 2.x.

## When NOT to use

- Applications already on Spring Boot 3: use spring-boot3-review.
- Language-level modernization without a framework upgrade: use java21-modernize.
- Several JVM services that need sequencing: use the jvm-enterprise-pack router.
- Non-Spring Jakarta EE or Java EE servers.
- Incremental rewrite behind a facade: use strangler-refactor-plan.

## Procedure

1. Inventory: Spring Boot version, Java version and key dependencies in the build file.
2. Scan `.java` and `.kt` files line by line with the rules in [references/equivalences.md](references/equivalences.md): SK036-R01 migratable `javax.*` imports, SK036-R06 JDK `javax.*` imports that must not change, SK036-R02 Spring Security 5 APIs (ignore comment lines).
3. Phased changes, verifying after each phase:
   - Phase 1: Java 17 or later in the build.
   - Phase 2: go through the Spring Boot 2.7 bridge if starting below 2.7.
   - Phase 3: change SK036-R01 imports to `jakarta.*`, preserving every SK036-R06 import.
   - Phase 4: refactor `WebSecurityConfigurerAdapter` and the matcher methods (SK036-R02); then Hibernate 6 and property renames.
4. Compile and run the tests after each phase before moving on.
5. Report findings as `file:line: RULE message`.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
