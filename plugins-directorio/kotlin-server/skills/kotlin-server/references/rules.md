# Server-side Kotlin coroutine rules

- [ ] SK037-R01 `GlobalScope.launch` or `GlobalScope.async`: never use `GlobalScope`; bind background tasks to an injected `CoroutineScope` or `coroutineScope { ... }`.
- [ ] SK037-R02 `runBlocking` inside a `suspend` function, Ktor route handler or Spring controller method.
- [ ] SK037-R03 `catch (e: Exception)` or `Throwable` inside a suspend function or handler without `CancellationException` handling (`if (e is CancellationException) throw e`) or `ensureActive()` before logging or translating the error.
- [ ] SK037-R04 Blocking calls in coroutines: `Thread.sleep` (use `delay()`), `DriverManager.getConnection`, `Files.readString/readAllBytes/write`; wrap JDBC and blocking file I/O in `withContext(ioDispatcher)`.
- [ ] SK037-R05 A `flow {}`, `channelFlow {}` or `callbackFlow {}` builder with no `.flowOn(...)` and no `.catch { }` guarding it.
- [ ] SK037-R06 Orphan launch: `CoroutineScope(...).launch/async` or `Job()`/`SupervisorJob().launch`; use a lifecycle-managed scope.
- [ ] SK037-R07 Hardcoded `Dispatchers.IO` inside a function body; inject a `CoroutineDispatcher` so tests can supply `StandardTestDispatcher`.
