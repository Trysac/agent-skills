---
name: dotnet-modern
description: "Review and modernize C# and .NET 8-10 services: minimal APIs, async/await, DI lifetimes, options pattern, EF Core migrations and N+1 queries. Use when reviewing .cs, csproj and EF migration files."
---

# Modern .NET review

Review and modernize C# and .NET 8-10 services. Claude reads the code and proposes minimal patches that preserve behaviour.

## When to use

- "Review this .NET service" or "migrate Startup.cs and controllers to Minimal APIs."
- "My code uses .Result, .Wait() or async void."
- "We create a new HttpClient per request."
- "Review these EF Core queries or generated migrations."

## When NOT to use

- Porting .NET Framework 4.x: use dotnet-framework-to-net8-migration.
- EF Core migration files in depth: use ef-core-migrations-review.
- Retries and circuit breakers: use resilience-review.
- NuGet dependency risks: use jvm-dotnet-deps-review.
- Async deadlocks in detail: use concurrency-review.

## Procedure

1. Inspect `.csproj` files for the target framework (`net8.0`, `net9.0`, `net10.0`) and the bootstrap style (`Program.cs` or `Startup.cs`).
2. Scan every `.cs` file (comments removed) for the high-priority patterns:
   - SK038-R01: `.Result`, `.Wait(`, or `.GetAwaiter().GetResult(` on tasks.
   - SK038-R02: `async void Name(` on a line without `EventArgs`.
   - SK038-R03: `new HttpClient(`; use `IHttpClientFactory`.
3. Walk [references/checklist.md](references/checklist.md) for DI lifetimes, options configuration and EF Core safety (R04 to R08).
4. Propose minimal, targeted patches.
5. Summarize findings and fixes as `file:line: RULE message`.

## Limits

Line-based heuristics; confirm each candidate in context.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
