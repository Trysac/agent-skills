---
name: agents-md-by-stack
description: "Generate a minimal, verified AGENTS.md for Go, Rust, JVM or .NET repos by reading the project: real build, test and lint commands, no generic filler. Use when creating or auditing agent context files."
---

# AGENTS.md by stack

Generate and verify a minimal `AGENTS.md` (at most 40 lines) backed by real repository sources: `go.mod`, `Cargo.toml`, `pom.xml`, `build.gradle(.kts)`, `*.csproj`/`*.sln`, `Makefile` and CI workflows. Claude reads the repo; it runs no build.

## When to use

- "Create a minimal AGENTS.md for this Go, Rust, JVM or .NET project."
- "Extract the real build, test and lint commands from this repo."
- "Audit my AGENTS.md and remove generic filler and unverified commands."

## When NOT to use

- Stacks other than Go, Rust, JVM and .NET.
- Shortening an existing long AGENTS.md or CLAUDE.md: use agent-docs-compressor.
- Security review of agent instructions: use agent-instructions-injection-review.
- Writing skills rather than repo context: use skill-trigger-writer and skill-portability.

## Procedure

1. Detect the stack by checking which manifest exists at the repo root:

   | Stack | Manifest |
   |---|---|
   | go | `go.mod` |
   | rust | `Cargo.toml` |
   | jvm | `pom.xml`, `build.gradle` or `build.gradle.kts` |
   | dotnet | `*.sln` or `*.csproj` (root, one or two levels down) |

   Exactly one stack must match (SK024-R05). With none or several, tell the user and ask which to use.
2. Collect real commands with their `file:line`:
   - Makefile: every target line `name:` becomes `make name`; recipe lines (tab-indented, leading `@` removed) are commands.
   - `.github/workflows/*.yml|yaml`: every `run:` line with inline content.
   - Stack defaults when nothing else exists: go `go build ./...`, `go test ./...`, `go vet ./...`; rust `cargo build`, `cargo test`; jvm `./gradlew build`/`./gradlew test` when `gradlew` exists, else `mvn test` with `pom.xml`, else `gradle test`; dotnet `dotnet build`, `dotnet test`.
3. Compose the draft using only discovered commands. Every non-empty line ends with `<!-- source: file:line -->` pointing at a real file and line.
4. Verify against [references/rules.md](references/rules.md) (SK024-R01 to R06), fixing violations.
5. Ask the user only for details that cannot be inferred.
6. Deliver the verified file within 40 lines.

## Template

```markdown
# AGENTS.md <!-- source: go.mod:1 -->
- Stack: `go` <!-- source: go.mod:1 -->
- Manifest: `go.mod` <!-- source: go.mod:1 -->
## Commands <!-- source: Makefile:1 -->
- Build: `go build ./...` <!-- source: Makefile:2 -->
- Test: `go test ./...` <!-- source: Makefile:5 -->
```

## Limits

Heuristic detection. Command text is checked for existence in sources, not by execution.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
