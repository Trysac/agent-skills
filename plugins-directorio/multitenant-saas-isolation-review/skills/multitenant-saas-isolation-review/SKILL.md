---
name: multitenant-saas-isolation-review
description: "Review a Java multi-tenant SaaS for cross-tenant leaks in queries, caches, queues and file paths, reporting rule IDs with file and line. Use when checking a multi-tenant Java SaaS for data leaks between tenants."
---

# Multi-tenant SaaS isolation review

Find likely cross-tenant leaks in a Java and Spring code base: queries, caches, queues, files and threads. Claude reads Java sources and SQL; it tests no live system. Use on your own code.

## When to use

- "Review the isolation between tenants" or "is there a leak between customers?"
- JPA repositories with `findAll`, or `@Query` without a tenant condition.
- `@Cacheable` with a key that has no tenant.
- File paths built without a tenant prefix.

## When NOT to use

- Non-Java services.
- OAuth and token validation: use oauth-oidc-review.
- Database row-level security policies in depth: check them in the database.
- Cache design beyond tenant keys (TTL, stampedes): use redis-cache-design-review.
- Runtime penetration testing between tenants.

## Procedure

1. Find how the tenant is resolved (filter, token, context) and the name of the tenant field (default `tenant_id`).
2. Apply the two line-based rules in [references/rules.md](references/rules.md) to `.java` and `.sql` files. Skip the rule entirely if no file mentions the tenant field at all, and say so.
3. Walk the layered checklist in `references/rules.md` for queues, files, threads and logs (not line-checkable).
4. Check that the tenant reaches async threads.
5. Propose a fix and a leak test for each finding.
6. Deliver a report: file, line, rule, fix. Confirm each finding by reading the code.

## Limits

Covers SK087-R01 and SK087-R03 by pattern; the rest by checklist. A tenant condition applied elsewhere (filter, RLS) is not seen by the pattern.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
