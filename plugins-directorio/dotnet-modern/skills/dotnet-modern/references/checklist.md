# .NET 8-10 modernization checklist

## Async and concurrency (SK038-R01, SK038-R02)
- [ ] Replace `.Result`, `.Wait()` and `.GetAwaiter().GetResult()` with `await`.
- [ ] Replace `async void` with `async Task` (except UI or framework event handlers taking `EventArgs`).
- [ ] Pass `CancellationToken` to asynchronous APIs.

## HTTP clients (SK038-R03)
- [ ] Replace `new HttpClient()` in services or endpoints with `IHttpClientFactory` or typed clients registered via `builder.Services.AddHttpClient<T>()`.

## Dependency injection and configuration (SK038-R04, SK038-R05)
- [ ] Never inject a Scoped `DbContext` into a Singleton; use `IDbContextFactory<TContext>` or a Scoped lifetime.
- [ ] Bind configuration sections to typed classes with `AddOptions<T>().BindConfiguration(...).ValidateOnStart()`.

## Entity Framework Core quick checks (SK038-R06, SK038-R07, SK038-R08)
- [ ] Avoid running queries or `Include(...)` inside `foreach` loops; batch with `Where(x => ids.Contains(x.Id))`.
- [ ] Filter with `.Where(...)` before `.ToListAsync()`.
- [ ] Inspect `Up(MigrationBuilder)` for accidental `DropColumn` or `DropTable` before applying migrations.
- [ ] Add `.AsNoTracking()` to read-only queries.
