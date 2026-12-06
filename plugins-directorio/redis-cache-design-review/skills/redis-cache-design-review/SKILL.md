---
name: redis-cache-design-review
description: "Review source code that uses Redis as a cache: key naming, missing TTLs, invalidation on writes, stampede risk and unbounded keys. Use when adding Redis caching or chasing stale cached data."
---

# Redis cache design review

Review the user's source code that uses Redis as a cache: key naming, missing TTLs, invalidation on writes, stampede risk and unbounded keys. Static and offline: Claude reads application code and never connects to Redis.

## When to use

- "Review the Redis caching in this code" (SET, GET, DEL on a Redis client).
- "Add caching here."
- "Stale data after an update" or "cache stampede."

## When NOT to use

- Redis server operations (memory policy, persistence, cluster sizing).
- Redis used as a queue or primary datastore.
- Cache keys mixing tenants in a Java SaaS: use multitenant-saas-isolation-review.
- Database query tuning behind the cache: use postgres-explain-review or mysql-explain-tuning.
- Retries and timeouts on the Redis client: use resilience-review.

## Procedure

1. Locate cache usage (identifiers containing redis, cache, jedis, rdb) in `.go .java .js .jsx .ts .tsx .cs .rs` files (skip `node_modules`, `vendor`, `target`, hidden folders).
2. Apply the six rules in [references/rules.md](references/rules.md); R01, R02 and R06 are line checks.
3. Group findings by key or key pattern.
4. Propose a TTL with jitter, locking or stale-while-revalidate.
5. Check invalidation on every write path by hand.
6. Write a short Markdown report as `file:line: RULE message`.

## Limits

Line based: a SET split over several lines is not checked.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
