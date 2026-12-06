---
name: dotnet-framework-to-net8-migration
description: "Plan a .NET Framework 4.x to .NET 8 migration project by project: dependency order, package compatibility, API blockers and test gates, from csproj, packages.config and sources. Use when planning a .NET Framework 4.x solution's move to .NET 8."
---

# .NET Framework to .NET 8 migration plan

Plan a .NET Framework 4.x to .NET 8 migration project by project: dependency order, package compatibility, API blockers and test gates. Claude reads `.csproj`, `packages.config` and sources; it never compiles or runs the solution and does not perform the port. Use on your own code only.

## When to use

- "Migrate this solution to .NET 8."
- "Which project do I migrate first?"
- Projects with `<TargetFrameworkVersion>v4.`, a `packages.config`, `System.Web`, `Global.asax`, `ServiceModel` or `app.config`.

## When NOT to use

- Code already on modern .NET: use dotnet-modern.
- EF6 to EF Core migration files after the port: use ef-core-migrations-review.
- Known vulnerabilities in NuGet packages: use jvm-dotnet-deps-review and a vulnerability scanner.
- Rewriting a large application behind facades: use strangler-refactor-plan.
- Performing the port itself.

## Procedure

1. Order the projects leaf to root. For every `*.csproj` (skip `bin`, `obj`) read each `<ProjectReference Include="...">` and take the file name without `.csproj` as the dependency. Then repeat: pick, in alphabetical order, the first project not yet emitted whose dependencies (that exist in the solution) are all emitted; print `order N: name`. If projects remain and none is ready, they are in or behind a cycle: report SK085-R06 listing them.
2. Scan for blockers (skip `bin`, `obj`, comment lines, and projects that already target `net8.0`+ or `netstandard2.x`):
   - SK085-R01: `System.Web` reference in a csproj, `System.Web` namespace in `.cs`, or a `Global.asax` file.
   - SK085-R02: WCF server APIs: `ServiceHost`, `ServiceContract`, `ServiceContractAttribute`, `System.ServiceModel`.
   - SK085-R05: `<COMReference`, a `<HintPath>` pointing into the GAC, `DllImport`, `ComImport`.
   Report `file:line: RULE message`.
3. Walk [references/checklist.md](references/checklist.md) for packages (SK085-R03) and Entity Framework 6 (SK085-R04).
4. Pick a strategy per project: retarget to netstandard2.0, multi-target, or port directly.
5. Propose characterization tests before each step.
6. Write the plan by phases, each with an exit criterion and a rollback.

## Output

The ordered project list, the findings, the strategy per project and the phased plan.

## Limits

Text-based detection; package compatibility must be checked against package metadata by the team.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
