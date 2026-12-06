# EXPLAIN rules and formulas

| Id | Detect |
|---|---|
| SK040-R01 | `Seq Scan` where `Rows Removed by Filter` / (actual rows (else plan rows) + removed) is above 0.90 |
| SK040-R02 | Row estimate off: ratio = actual / plan rows is above 10 or below 0.1 (an actual of 0 with plan rows above 10 also counts); needs `Plan Rows` above 0 |
| SK040-R03 | `Sort Method: external` or `Sort Space Type: Disk` (sort spilled to disk) |
| SK040-R04 | A `Seq Scan` with `Actual Loops` of 10 or more under a `Nested Loop`: repeated scans of an unindexed inner side |
| SK040-R05 | An `Index Scan` node with `Rows Removed by Filter` of 100 or more and removed / (removed + kept) at least 0.50 |
| SK040-R06 | SQL anti-patterns: `SELECT *`, `LIKE '%x'` (leading wildcard), a function (`LOWER`, `UPPER`, `DATE`, `CAST`) on a column in `WHERE` |
| SK040-R07 | A plan without `ANALYZE` runtime counters (no `Actual Rows`, no `actual time=`) |

## Node self time (show the arithmetic)

1. inclusive = Actual Total Time x Actual Loops.
2. self = inclusive of the node - sum of inclusive of its direct children.
3. Rank nodes by self time; the largest is the bottleneck.

Worked example: parent total 120 ms x 1 loop = 120; child A 30 ms x 1 = 30; child B 0.5 ms x 100 loops = 50. Parent self = 120 - (30 + 50) = 40 ms; B costs 50 ms exclusive, A 30 ms. Bottleneck: B (many loops), then the parent.

Ratio example: plan rows 100, actual rows 5000: 5000 / 100 = 50, above 10: R02. Seq Scan removed 95000, kept 5000: 95000 / 100000 = 0.95, above 0.90: R01.
