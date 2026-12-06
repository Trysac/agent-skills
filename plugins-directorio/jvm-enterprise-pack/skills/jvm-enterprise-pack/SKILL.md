---
name: jvm-enterprise-pack
description: "Orchestrates a full JVM backend review: schema and indexes, tenant isolation, payment webhooks, consumer contracts and an incremental refactor plan. Use when a Spring, Java or Kotlin service needs an end-to-end review."
---

# JVM enterprise review pack

Routes an end-to-end review of a JVM backend to five component skills and merges their findings into one report. This file holds the routing and the flow; the review rules live in the component skills. Claude reads files only; nothing is compiled or executed. Use on your own code.

## When to use

- "Give me an integral review of this Spring, Java or Kotlin backend."
- The request mentions several areas at once: data, tenants, payments, contracts.

## When NOT to use

- A single focused review: call the specific skill directly.
- Non-JVM services.
- Spring Boot 2 to 3 upgrades: use spring-boot-2to3-migration.
- Infrastructure review: use cloud-finops-iac-pack.
- Missing sub-skills: the router only sequences skills that are installed.

## Component skills

| Skill | Area |
|---|---|
| schema-index-design-review | schema, constraints, indexes (base step) |
| multitenant-saas-isolation-review | tenant leaks in queries, cache, queues, files |
| webhook-payment-idempotency-review | signature, retries, duplicates, reconciliation |
| contract-testing-pact | consumer-provider contracts and verification |
| strangler-refactor-plan | turns findings into verifiable steps with a return point |

## Procedure

1. Inventory by file names only and fill this table (case-insensitive substring or suffix tests):

   | Marker | Looks for |
   |---|---|
   | build | `pom.xml` (maven), `build.gradle(.kts)` or `settings.gradle(.kts)` (gradle) |
   | language | `.java`, `.kt`/`.kts` |
   | db | `.sql`, `/db/migration/`, `changelog`, `flyway`, `liquibase`, `Repository.java|kt` |
   | queue | `kafka`, `rabbit`, `sqs`, `queue`, `jms` |
   | payment | `stripe`, `paypal`, `adyen`, `payment`, `billing`, `webhook` |
   | tenant | `tenant` |
   | contract | `openapi`, `swagger`, `pact`, `client.java|kt`, `controller.java|kt`, `feign`, `kafka`, `rabbit`, `queue` |

   If neither a build tool nor a JVM language is present, stop: not a JVM project.
2. Route: schema-index-design-review if db; multitenant-saas-isolation-review if db, tenant or queue; webhook-payment-idempotency-review if payment; contract-testing-pact if contract; strangler-refactor-plan always last. Record each skipped skill and why (for example `no-payment-markers`).
3. Run the routed skills in that order: the schema model feeds the tenant review (tenant column, cache keys, file paths).
4. Consolidate: merge duplicate findings, assign severity and effort.
5. Run strangler-refactor-plan on the high-severity findings to order the refactor.
6. Confirm the route with the user: detection by file names can miss or over-match.
7. Emit the consolidated report.

## Report headings

Executive summary (top 3 risks); Scope and omissions; Findings table (id, source skill, severity, effort, evidence file:line); Dependency map between findings; Plan by waves (quick, structural); Recommended contract tests; Assumptions and limits.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
