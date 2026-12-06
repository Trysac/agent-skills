# Redis cache rules (SK077)

| Id | Check | Line detection (skip comment lines) |
|---|---|---|
| R01 | Every SET has a TTL (EX/PX, SETEX or EXPIRE); prefer a TTL with jitter | A call `redis|cache|rdb|jedis...set|setnx|stringset(` ending the line with no `ex`, `px`, `exat`, `pxat` token and none of ttl, expir, timeout, duration, seconds, minutes, hours, `time.` |
| R02 | Every key starts with a namespace such as `user:` and a version when the format can change | A `set/setnx/setex/get/del/delete/stringset/stringget(` call whose first string literal key has no `:` after at least one character |
| R03 | Keys are built only from bounded data (ids, enums); never from a full query string, URL or body | Manual |
| R04 | Every write path to the database deletes or rewrites the cached key | Manual |
| R05 | A get-miss-compute-set flow has a lock, single-flight, TTL jitter or stale-while-revalidate | Manual |
| R06 | No `KEYS *` in application code; use SCAN or an index set | `keys("...*` on a cache client, or a `"KEYS ...*"` string |
