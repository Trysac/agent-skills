# Property and mutation rules

## Core property patterns (SK017-R01 to R03)

| Rule | Pattern | Invariant | Targets |
|---|---|---|---|
| R01 | Roundtrip | `decode(encode(x)) == x` | codecs, serializers, parsers, formatters |
| R02 | Idempotence | `f(f(x)) == f(x)` | normalize, canonicalize, sanitize, trim, deduplicate |
| R03 | Invariant plus permutation | `isOrdered(sort(xs)) && count(sort(xs)) == count(xs)` | sorting, ranking, partitioning |

## Property smells (R04, R05)
- R04 constant generator: never use `Arbitraries.just(1)`, `rapid.Just(1)` or `Gen.Constant(1)` as the sole generator; constrain ranges instead (`Arbitraries.integers().between(1, 10_000)`).
- R05 trivial property: never leave `assertTrue(true)` or `assertEquals(x, x)` inside a property.

## PIT surviving mutant triage (R06 to R10)
1. R06 `ConditionalsBoundaryMutator`: off-by-one boundary (`<` vs `<=`). Add tests at `limit - 1`, `limit` and `limit + 1`.
2. R07 `ReturnValsMutator` or `*ReturnsMutator`: return value ignored or unasserted. Assert the exact return value.
3. R08 `NO_COVERAGE`: code never executed by tests. Add a test or remove dead code.
4. R09 mutation score below the threshold: kill R06 and R07 survivors first.
5. R10 candidate equivalent mutant: mutations in `hashCode`, `toString`, logging or pre-allocation capacity hints must be reviewed and documented, never silently ignored.
