# Legacy Java seams checklist

Use before recording golden master files so captured outputs remain deterministic.

## 1. Time and clock seams (SK015-R02, SK015-R04)
- [ ] Replace `Instant.now()`, `LocalDateTime.now()`, `LocalDate.now()` with versions taking an injected `java.time.Clock`.
- [ ] Replace `new Date()` and `System.currentTimeMillis()` with `clock.millis()`.
- [ ] In characterization tests pass `Clock.fixed(Instant.parse("2025-01-01T00:00:00Z"), ZoneOffset.UTC)`.

## 2. Randomness and identifier seams (SK015-R02, SK015-R04)
- [ ] Replace `UUID.randomUUID()` with a `Supplier<UUID>` seam or deterministic sequence in tests.
- [ ] Replace `new Random()` and `Math.random()` with an injected `Random` seeded with a constant (for example `new Random(42L)`).

## 3. Object serialization stability (SK015-R02)
- [ ] Value objects override `toString()` or serialize via deterministic JSON fields, never the default `ClassName@hexHashCode`.
- [ ] Sort map keys and set elements before writing `.approved.json` files.

## 4. Golden file hygiene (SK015-R03, SK015-R06)
- [ ] Every `.approved.json` is non-empty and contains valid structured output.
- [ ] Delete or approve every `.received` file before committing.
