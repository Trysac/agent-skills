# Causes and minimal fixes

## Catalogue (use as a checklist)
- [ ] SK091-R01 timing: `Thread.sleep` or `TimeUnit.X.sleep` used to wait for another thread or an async result.
- [ ] SK091-R02 time: `now()`, `new Date()`, `System.currentTimeMillis()` in code or assertions.
- [ ] SK091-R03 randomness: `new Random()` without a seed, `Math.random()`, `ThreadLocalRandom`, `UUID.randomUUID()` feeding an assertion.
- [ ] SK091-R04 shared state: mutable `static` fields, or static collections that tests fill.
- [ ] SK091-R05 ordering: `@TestMethodOrder`, `@Order`, or a test that needs another test first.
- [ ] SK091-R06 I/O: real network, a fixed port, or an absolute path.
- [ ] SK091-R07 iteration order: `HashMap` or `HashSet` content compared in order.

## Minimal fixes
- Timing: replace the sleep with a latch, a future with a timeout, or a polling loop that stops as soon as the condition holds.
- Time: pass a `java.time.Clock` into the code and use `Clock.fixed(...)` in the test.
- Randomness: use a fixed seed such as `new Random(42)`; log the seed when it must vary.
- Shared state: make the field `final` and immutable, or build it in `@BeforeEach`.
- Ordering: make every test create what it needs; drop the ordering annotation.
- I/O: bind port 0, use `@TempDir`, or a fake server.
- Iteration order: use `LinkedHashMap`, `LinkedHashSet` or `TreeMap`, or compare as sets.

## Temporary quarantine
Disable the test with a reason and a date, and open a task:

```java
@Disabled("flaky SK091-R01, quarantined 2026-01-15, fix by 2026-02-15")
```
