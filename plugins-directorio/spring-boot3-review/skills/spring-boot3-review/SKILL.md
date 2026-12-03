---
name: spring-boot3-review
description: "Review Spring Boot 3 backends from source and application config: @Transactional pitfalls, JPA N+1, Spring Security config, secrets and Actuator exposure in application properties, idempotency and request limits, with an eight-rule checklist. Claude reads the files; nothing is run. Use on Spring controllers, services, entities and application.yml. Use on Spring controllers, services, entities and application.yml."
---

# Spring Boot 3 review

Review a Spring Boot 3 backend from its source files and `application*.yml|properties`. Read only: Claude never runs the application, never connects to a database and never prints a secret in full.

## When to use

- "Review this Spring controller or service."
- Code with `@Transactional`, `@Entity`, `@OneToMany` or a `SecurityFilterChain`.
- Slow queries caused by lazy loading, or a review of `application.yml`.

## Procedure

1. Identify modules, controllers, services and entities (Glob `**/*.java`, `**/*.kt`, `application*.yml|yaml|properties`).
2. Search for the line patterns below with Grep, then read each hit in context and decide if it is real ([references/checklist.md](references/checklist.md) has the eight-rule checklist with fixes).
3. Apply the judgment rules (R01 self-invocation, R03 lazy access in loops, R06, R07) by reading the code.
4. Check that security is not open by default: every route should end in `anyRequest().authenticated()`.
5. Review `application.yml` and every profile file for secrets and Actuator exposure.
6. Propose the smallest fix: a fetch join or `@EntityGraph`, `@Size` limits, a service-layer `@Transactional`.
7. Deliver a report ordered by severity (high, medium, low): `SK035-Rxx file:line message`, with why and fix. Quote a secret as its first 4 characters plus `****`. Findings in dev, local, test or demo profile files are lower severity.

## Line patterns (skip comment lines)

| Rule | Look for |
|---|---|
| SK035-R01 | `@Transactional` followed (next code line) by a `private` method: ignored by the Spring proxy |
| SK035-R02 | `@Transactional` in a class annotated `@Controller` or `@RestController`: move it to the service |
| SK035-R03 | `@OneToMany`, `@ManyToMany` or `@ElementCollection` with `FetchType.EAGER` on the same line |
| SK035-R04 | `.findAll()` with no arguments in a controller |
| SK035-R05 | `anyRequest().permitAll()`; CSRF disabled (`csrf` ... `disable`) without a comment on the previous line and without `STATELESS` session policy in the file |
| SK035-R06 | a `@PostMapping` (or `RequestMethod.POST` mapping) in a file with no mention of idempotency or duplicate protection |
| SK035-R07 | `@RequestBody` without `@Valid`; DTO strings and lists without `@Size`; no rate limit (judgment) |
| SK035-R08 (config files) | Actuator `exposure.include` containing `*`, `env`, `heapdump`, `threaddump`, `configprops` or `shutdown`; shutdown endpoint `enabled: true`; a key containing password, secret, api-key or token with a literal value (not a `${...}` placeholder, not true/false/number) |

## Report rules

- Order by severity: high, medium, low.
- A finding is a suspicion until you read the surrounding code.
- Out of scope: Spring Boot 2 to 3 migration, a full OAuth audit.

## Limits

Line-based and approximate; it does not see everything a compiler would. A clean result is not proof of safety.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
