# agent-skills

A Claude Code plugin marketplace with the lite editions of 121 Agent Skills by [José Miguel Gómez](https://josemiguelgomez.dev) ([@Trysac](https://github.com/Trysac)). Each skill is a `SKILL.md` folder with its references and, where it has one, a standard-library script. Each skill is its own plugin, so you install only the ones you need.

## Install

In Claude Code, add the marketplace and then install any plugin from it:

```text
/plugin marketplace add Trysac/agent-skills
/plugin install eu-ai-act-checklist@trysac-skills
```

The marketplace is named `trysac-skills` (the name `agent-skills` is reserved by Claude Code), so install ids are `<plugin>@trysac-skills`. The same commands work in your shell as `claude plugin marketplace add Trysac/agent-skills` and `claude plugin install <plugin>@trysac-skills`.

Plugin skills are namespaced by the plugin name, so an installed skill runs as `/<plugin>:<skill>`, for example `/skill-linter:skill-linter`. Claude can also load a skill on its own when your request matches its description.

## Skills


### Agent and LLM security

| Plugin | What it does | Source |
| --- | --- | --- |
| `agent-config-audit` | Audit .claude/settings*.json, Codex and Cursor agent configs for broad allow rules, missing deny rules and secrets in approved commands; propose a minimal patch. | [sk001-agent-config-audit](https://github.com/Trysac/sk001-agent-config-audit) |
| `skill-supply-guard` | Audit a third-party SKILL.md folder before installing: prompt injection, exfiltration, env reads, network plus local files, obfuscation, dangerous scripts. Returns install/review/reject verdict with line evidence. | [sk002-skill-supply-guard](https://github.com/Trysac/sk002-skill-supply-guard) |
| `agent-instructions-injection-review` | Review AGENTS.md, CLAUDE.md and your own skills for indirect prompt injection surfaces and dangerous instructions: hidden text, unbounded autonomy, untrusted content paths. Reports findings with line evidence. | [sk003-agent-instructions-injection-review](https://github.com/Trysac/sk003-agent-instructions-injection-review) |
| `agent-threat-model` | Build a threat model for an AI agent: assets, tools, trust boundaries, permissions, blast radius, STRIDE adapted to agents. Produces a Markdown report with ranked threats and mitigations. | [sk004-agent-threat-model](https://github.com/Trysac/sk004-agent-threat-model) |
| `mcp-security-review` | Review an MCP server's design and a client's .mcp.json for tool poisoning, confused deputy, SSRF, excessive scopes, token handling and unsafe origins. Produces findings with evidence and fixes. | [sk005-mcp-security-review](https://github.com/Trysac/sk005-mcp-security-review) |
| `agent-ci-hardening` | Harden CI workflows used by coding agents: GITHUB_TOKEN permissions, action pinning by SHA, pull_request_target risks, untrusted inputs in run steps. Covers GitHub Actions, GitLab CI and Azure Pipelines. | [sk006-agent-ci-hardening](https://github.com/Trysac/sk006-agent-ci-hardening) |
| `agent-sandbox-policy` | Design and validate a sandbox policy for an autonomous agent: allowed paths, commands and network by risk tier, with templates and a validator. Decides isolation level; does not build containers. | [sk010-agent-sandbox-policy](https://github.com/Trysac/sk010-agent-sandbox-policy) |
| `agent-manifest-lint` | Lint an AI agent manifest (JSON) for least privilege. Flags wildcard or root permissions, undeclared or unused tool grants, sensitive write paths and inline secrets. | [u224-agent-manifest-lint](https://github.com/Trysac/u224-agent-manifest-lint) |
| `owasp-llm-checklist` | Review LLM app code against the OWASP Top 10 for LLM Applications 2025. Runs a static scan for 10 risky patterns, answers 10 review questions from the code and writes a report. | [u070-owasp-llm-checklist](https://github.com/Trysac/u070-owasp-llm-checklist) |
| `agentic-top10-review` | Review agent application code against the OWASP Agentic AI Top 10 (not the LLM Top 10): tool misuse, memory poisoning, privilege, goal hijack, inter-agent trust. Maps findings to repo locations. | [sk009-agentic-top10-review](https://github.com/Trysac/sk009-agentic-top10-review) |

### Skills, MCP and context

| Plugin | What it does | Source |
| --- | --- | --- |
| `skill-linter` | Lint agent skill folders (SKILL.md) for frontmatter, name, description limits, trigger cues, body length and broken links. | [u029-skill-linter](https://github.com/Trysac/u029-skill-linter) |
| `skill-trigger-writer` | Write and test skill descriptions that actually trigger: draft the frontmatter description, build positive and negative activation cases, and score them. | [sk021-skill-trigger-writer](https://github.com/Trysac/sk021-skill-trigger-writer) |
| `skill-evals` | Design golden-case evals for a skill or agent, define rubrics, and compare runs of two versions to detect regressions. Provider-neutral; works on exported result files. | [sk027-skill-evals](https://github.com/Trysac/sk027-skill-evals) |
| `skill-context-budget` | Measure per-turn token cost of installed skills, CLAUDE.md/AGENTS.md and MCP tool definitions, then rank what to trim. | [sk019-skill-context-budget](https://github.com/Trysac/sk019-skill-context-budget) |
| `agent-docs-compressor` | Compress SKILL.md, AGENTS.md and CLAUDE.md without losing instructions: find redundancy, move rare detail into references/ with progressive disclosure, and produce a verifiable diff. | [sk020-agent-docs-compressor](https://github.com/Trysac/sk020-agent-docs-compressor) |
| `mcp-tool-design` | Review and design MCP tools for agents: granularity, names, input schemas, agent-friendly errors, pagination, and consolidating servers with too many tools. | [sk022-mcp-tool-design](https://github.com/Trysac/sk022-mcp-tool-design) |
| `mcp-schema-lint` | Lint a saved MCP tools/list JSON file for invalid tool names, weak descriptions, untyped input schema parameters and token bloat. | [u023-mcp-schema-lint](https://github.com/Trysac/u023-mcp-schema-lint) |
| `a2a-agent-card` | Validate and build A2A protocol Agent Cards (v1.0.0 field rules) with JSON-path issues, media type and URL checks, and the well-known discovery URL. | [u124-a2a-agent-card](https://github.com/Trysac/u124-a2a-agent-card) |
| `skill-portability` | Convert and validate a skill across Claude Code, Codex and Cursor: paths, frontmatter fields and rule formats, with a compatibility matrix. | [sk023-skill-portability](https://github.com/Trysac/sk023-skill-portability) |
| `agents-md-by-stack` | Generate a minimal, verified AGENTS.md for Go, Rust, JVM or .NET repos by reading the project: real build, test and lint commands, no generic filler. | [sk024-agents-md-by-stack](https://github.com/Trysac/sk024-agents-md-by-stack) |
| `skill-overlap-detector` | Detect installed skills that overlap or contradict: duplicate triggers, near-identical descriptions and opposing instructions. | [sk025-skill-overlap-detector](https://github.com/Trysac/sk025-skill-overlap-detector) |
| `subagent-contracts` | Define and validate subagent contracts: inputs, outputs, when to delegate, acceptance criteria and context budget. | [sk026-subagent-contracts](https://github.com/Trysac/sk026-subagent-contracts) |

### Code quality and testing

| Plugin | What it does | Source |
| --- | --- | --- |
| `go-test-craft` | Generate and review idiomatic Go tests: table-driven subtests, t.Helper, t.Parallel, fuzz targets and -race checks. | [sk011-go-test-craft](https://github.com/Trysac/sk011-go-test-craft) |
| `ai-test-reviewer` | Review AI-generated tests for empty assertions, tautologies, tests that only verify mocks and fake coverage. | [sk012-ai-test-reviewer](https://github.com/Trysac/sk012-ai-test-reviewer) |
| `error-handling-review` | Review error handling in Go (errors.Is/As, wrapping), Rust (Result, thiserror, anyhow, unwrap) and Kotlin (Result, exceptions, coroutines). | [sk018-error-handling-review](https://github.com/Trysac/sk018-error-handling-review) |
| `dead-code-finder` | Find dead Python code (unused imports, functions, classes, methods, variables, unreachable statements) with confidence scores. | [u278-dead-code-finder](https://github.com/Trysac/u278-dead-code-finder) |
| `diff-coverage` | Measure test coverage of only the lines a change adds, by joining a unified diff with a Cobertura XML or coverage.py JSON report. | [u293-diff-coverage](https://github.com/Trysac/u293-diff-coverage) |
| `commit-msg-lint` | Check and fix commit messages against Conventional Commits 1.0.0 with ten rules (C001-C010) and safe auto-fix suggestions. | [u172-commit-msg-lint](https://github.com/Trysac/u172-commit-msg-lint) |
| `pr-size-guard` | Measure pull request size from git numstat or a diff, skipping lock and generated files, and plan how to split big changes into reviewable slices. | [u272-pr-size-guard](https://github.com/Trysac/u272-pr-size-guard) |
| `repo-health` | Score a local repository on docs, tests, CI, security and maintenance with ten weighted offline checks and an A-F grade. | [u083-repo-health](https://github.com/Trysac/u083-repo-health) |
| `concurrency-review` | Review concurrency in Go, Java/JVM and C# async: goroutine leaks, deadlocks, data races, async void, blocking calls and pinned virtual threads. | [sk013-concurrency-review](https://github.com/Trysac/sk013-concurrency-review) |
| `pr-risk-rollback` | Classify a pull request by risk from its diff (migrations, config, auth, public API, dependencies) and write a rollback plan. | [sk014-pr-risk-rollback](https://github.com/Trysac/sk014-pr-risk-rollback) |
| `characterization-tests` | Create characterization (golden master) tests for legacy Java code before refactoring: find seams, record current behavior, detect nondeterminism and verify it is unchanged. | [sk015-characterization-tests](https://github.com/Trysac/sk015-characterization-tests) |
| `api-hallucination-check` | Verify that APIs used in changed Go, Rust or Java code exist with the same signature in the project and its local dependency sources, offline. | [sk016-api-hallucination-check](https://github.com/Trysac/sk016-api-hallucination-check) |
| `property-mutation-testing` | Guide property-based testing (jqwik, rapid, FsCheck) and mutation testing (PIT, Stryker.NET, go-mutesting): derive properties, configure tools and triage surviving mutants. | [sk017-property-mutation-testing](https://github.com/Trysac/sk017-property-mutation-testing) |
| `flaky-test-triage` | Diagnose flaky Java tests by cause: timing, shared state, ordering, randomness, time and I/O. Reads test sources and returns causes with minimal fixes. Does not run tests. | [sk091-flaky-test-triage](https://github.com/Trysac/sk091-flaky-test-triage) |
| `contract-testing-pact` | Write and review consumer-provider contract tests (Pact style) for Kotlin/Java services: interactions, matchers, provider states and verification. Reads sources and pact JSON files. | [sk092-contract-testing-pact](https://github.com/Trysac/sk092-contract-testing-pact) |
| `risk-based-test-strategy` | Build a risk-based test strategy: score modules by impact and likelihood, compare with existing tests and rank what to test first instead of chasing a coverage percentage. | [sk093-risk-based-test-strategy](https://github.com/Trysac/sk093-risk-based-test-strategy) |

### Application security and supply chain

| Plugin | What it does | Source |
| --- | --- | --- |
| `sast-rules-mini` | Scan Python code for ten AST security issues: eval/exec, shell=True, pickle, unsafe yaml, weak hashes, disabled TLS, hardcoded secrets, SQL built from strings, mktemp, debug=True. | [u160-sast-rules-mini](https://github.com/Trysac/u160-sast-rules-mini) |
| `secrets-precommit` | Scan files for leaked secrets (cloud, GitHub, Slack, Stripe, Google, AI keys, private keys, high-entropy assignments) with output that never prints the secret. | [u071-secrets-precommit](https://github.com/Trysac/u071-secrets-precommit) |
| `typosquat-detector` | Flag PyPI and npm package names that imitate popular packages (homoglyphs, separator tricks, affixes, one-edit typos) and say which rule matched. | [u256-typosquat-detector](https://github.com/Trysac/u256-typosquat-detector) |
| `sbom-diff` | Compare two CycloneDX 1.4-1.6 JSON SBOMs and report added, removed, upgraded, downgraded components and license changes by purl. | [u069-sbom-diff](https://github.com/Trysac/u069-sbom-diff) |
| `sarif-merge` | Merge SARIF 2.1.0 logs from several scanners into one de-duplicated log and mark results new, unchanged or absent versus a baseline. | [u260-sarif-merge](https://github.com/Trysac/u260-sarif-merge) |
| `go-deps-review` | Review Go dependencies offline from go.mod and go.sum: replace directives, vanity imports, pseudo-versions, retracted or deprecated modules, licenses. Produces a risk report; govulncheck is suggested, not run. | [sk007-go-deps-review](https://github.com/Trysac/sk007-go-deps-review) |
| `jvm-dotnet-deps-review` | Review Maven, Gradle and NuGet dependency files offline: floating versions, untrusted or HTTP repositories, typosquatting-like names, missing checksums, license hints. Produces a risk report. | [sk008-jvm-dotnet-deps-review](https://github.com/Trysac/sk008-jvm-dotnet-deps-review) |
| `oauth-oidc-review` | Review OAuth2/OIDC implementations in code and config: PKCE, state/nonce, JWT validation, redirect URI matching, token storage and scopes. Provider-neutral; works on files only. | [sk041-oauth-oidc-review](https://github.com/Trysac/sk041-oauth-oidc-review) |
| `iac-secrets-review` | Find secrets in Terraform, Helm and Kustomize files and plan migration to SOPS, Vault or external-secrets. Reports locations and rule IDs only; never prints, copies or logs a secret value. | [sk050-iac-secrets-review](https://github.com/Trysac/sk050-iac-secrets-review) |
| `solidity-contract-review` | Defensive static review of your own Solidity contracts: reentrancy, access control, unchecked arithmetic and unsafe calls. Reads .sol files only; never deploys or touches a chain. | [sk086-solidity-contract-review](https://github.com/Trysac/sk086-solidity-contract-review) |
| `multitenant-saas-isolation-review` | Review a Java multi-tenant SaaS for cross-tenant leaks in queries, caches, queues and file paths. Reads Java sources and SQL; reports rule IDs with file and line. | [sk087-multitenant-saas-isolation-review](https://github.com/Trysac/sk087-multitenant-saas-isolation-review) |
| `webhook-payment-idempotency-review` | Review payment webhook receivers and payment calls in Kotlin for signature checks, retries, duplicate events and reconciliation. Reads Kotlin/Java sources; provider-neutral. | [sk088-webhook-payment-idempotency-review](https://github.com/Trysac/sk088-webhook-payment-idempotency-review) |
| `hallucinated-dependency-check` | Check dependency manifests offline and flag package names that look hallucinated or suspicious before installing. Uses local heuristics and a bundled data file only; makes no network calls. | [sk095-hallucinated-dependency-check](https://github.com/Trysac/sk095-hallucinated-dependency-check) |

### Privacy and compliance

| Plugin | What it does | Source |
| --- | --- | --- |
| `eu-ai-act-checklist` | Build an EU AI Act (2024/1689 as amended by 2026/1744) obligations checklist for an AI system. Not legal advice. | [u190-eu-ai-act-checklist](https://github.com/Trysac/u190-eu-ai-act-checklist) |
| `personal-data-map` | Map personal data in SQL schemas: parse CREATE TABLE, classify columns by name, flag special categories and tables linked to people by foreign keys. | [u287-personal-data-map](https://github.com/Trysac/u287-personal-data-map) |
| `eu-ai-act-classification-dossier` | Classify an AI system under the EU AI Act (role, Annex III area, transparency duties) and build an evidence dossier of obligations and gaps. Not legal advice; rules file carries its verification date. | [sk051-eu-ai-act-classification-dossier](https://github.com/Trysac/sk051-eu-ai-act-classification-dossier) |
| `soc2-evidence-map` | Map SOC 2 trust criteria to evidence found in a repo, IaC and CI config, and list gaps with suggested owners. File-only, no cloud access. Not legal or audit advice; criteria data carries a verification date. | [sk052-soc2-evidence-map](https://github.com/Trysac/sk052-soc2-evidence-map) |
| `dpia-privacy-by-design` | Draft a data protection impact assessment (GDPR, Peru Law 29733) from a processing description: purpose, lawful basis, risks, measures, residual risk. Not legal advice; rules carry a verification date. | [sk053-dpia-privacy-by-design](https://github.com/Trysac/sk053-dpia-privacy-by-design) |
| `iso42001-evidence-pack` | Build an ISO/IEC 42001 AI management system pack: scope, AI policy and an evidence register mapped to clauses, with gaps. Not legal or certification advice; clause data carries a verification date. | [sk055-iso42001-evidence-pack](https://github.com/Trysac/sk055-iso42001-evidence-pack) |
| `ai-bom-system-card` | Inventory models, datasets, providers and limits of an AI system from repo files and write an auditable AI-BOM and system card. Reads files only; never reads environment variables or secrets. | [sk056-ai-bom-system-card](https://github.com/Trysac/sk056-ai-bom-system-card) |
| `nist-ai-rmf-control-map` | Map an AI project to NIST AI RMF functions (Govern, Map, Measure, Manage) with controls and repo evidence, and list gaps. Not legal advice; framework data carries a verification date. | [sk057-nist-ai-rmf-control-map](https://github.com/Trysac/sk057-nist-ai-rmf-control-map) |
| `ai-usage-policy-provenance` | Draft a team AI usage policy and a provenance convention for AI-generated code (commit trailers, PR labels, review rules), and check a repo against it. File-only, no network. | [sk058-ai-usage-policy-provenance](https://github.com/Trysac/sk058-ai-usage-policy-provenance) |
| `pii-in-logs-review` | Review C# logging code for personal data and secrets leaking into logs: interpolated values, whole-object logging, headers and exceptions. Never prints the matched value, only file, line and rule. | [sk094-pii-in-logs-review](https://github.com/Trysac/sk094-pii-in-logs-review) |
| `ai-compliance-pack` | Orchestrates AI compliance work: EU AI Act classification, DPIA, AI-BOM and system card, ISO 42001 evidence and team AI usage policy, from one shared system profile. | [sk097-ai-compliance-pack](https://github.com/Trysac/sk097-ai-compliance-pack) |

### APIs, docs and configuration

| Plugin | What it does | Source |
| --- | --- | --- |
| `openapi-diff` | Compare two OpenAPI 3.0/3.1 JSON specs and classify each change as breaking, warning or info with ten rules. | [u057-openapi-diff](https://github.com/Trysac/u057-openapi-diff) |
| `openapi-style-lint` | Lint an OpenAPI 3.0/3.1 JSON document against ten style rules (operationId, kebab-case paths, tags, summaries, response descriptions) and apply safe idempotent autofixes. | [u149-openapi-style-lint](https://github.com/Trysac/u149-openapi-style-lint) |
| `docs-link-check` | Check Markdown docs offline for broken relative links, case-sensitive path mismatches, missing heading anchors and links that escape the root. | [u274-docs-link-check](https://github.com/Trysac/u274-docs-link-check) |
| `dotenv-schema` | Validate .env files against a JSON schema (string, int, bool, enum, url, duration, pattern) and generate a .env.example. Prints key names only, never values. | [u275-dotenv-schema](https://github.com/Trysac/u275-dotenv-schema) |
| `api-docs-diataxis` | Structure API docs into Diataxis quadrants (tutorial, how-to, reference, explanation) and check that every example matches the OpenAPI spec or code. File-only, no network. | [sk054-api-docs-diataxis](https://github.com/Trysac/sk054-api-docs-diataxis) |
| `api-breaking-change-policy` | Classify API contract changes as breaking, risky or safe and define a deprecation and versioning policy. Reads a change list or OpenAPI snippets; outputs a policy and per-change verdicts. | [sk090-api-breaking-change-policy](https://github.com/Trysac/sk090-api-breaking-change-policy) |

### Backend and infrastructure

| Plugin | What it does | Source |
| --- | --- | --- |
| `spring-boot3-review` | Review Spring Boot 3 backends: @Transactional pitfalls, JPA N+1, Spring Security config, application properties, auth, idempotency and request limits. | [sk035-spring-boot3-review](https://github.com/Trysac/sk035-spring-boot3-review) |
| `zero-downtime-migrations` | Review SQL migration files (Flyway, Liquibase, goose, sqlx) for blocking operations and plan expand/contract changes with no downtime. Works on files only, never on a live database. | [sk039-zero-downtime-migrations](https://github.com/Trysac/sk039-zero-downtime-migrations) |
| `k8s-manifest-review` | Review rendered Kubernetes manifests for resources, probes, securityContext, PDB and RBAC; explain each finding and propose a minimal YAML patch. Works on files only, never on a cluster. | [sk045-k8s-manifest-review](https://github.com/Trysac/sk045-k8s-manifest-review) |
| `terraform-plan-review` | Review a terraform show -json plan: flag deletes and replacements, estimate rough monthly cost delta by resource type, surface drift, and give a go/no-go summary. File-only, no cloud access. | [sk046-terraform-plan-review](https://github.com/Trysac/sk046-terraform-plan-review) |
| `outbox-idempotency` | Review messaging code and config for the transactional outbox, idempotent consumers, retries, DLQ and offset commits (Kafka and similar). Works on Kotlin/Java sources and properties files. | [sk043-outbox-idempotency](https://github.com/Trysac/sk043-outbox-idempotency) |
| `resilience-review` | Audit remote-call resilience in .NET, Java and Go: timeouts, retries with backoff and jitter, circuit breakers, bulkheads, retry amplification and idempotency of retried calls. | [sk044-resilience-review](https://github.com/Trysac/sk044-resilience-review) |
| `dockerfile-hardening` | Harden and slim Dockerfiles for Go, Rust, JVM and .NET: multi-stage builds, minimal base, non-root user, pinned versions, layer cache order. Rewrites with explanations. File-only. | [sk047-dockerfile-hardening](https://github.com/Trysac/sk047-dockerfile-hardening) |
| `jvm-enterprise-pack` | Orchestrates a full JVM backend review: schema and indexes, tenant isolation, payment webhooks, consumer contracts and an incremental refactor plan. | [sk096-jvm-enterprise-pack](https://github.com/Trysac/sk096-jvm-enterprise-pack) |

### AI evaluation and LLMOps

| Plugin | What it does | Source |
| --- | --- | --- |
| `agent-trajectory-evals` | Evaluate agent trajectories from exported transcripts: tool-call sequence, redundant steps, loops and policy violations, with a deterministic report and rubric for the final outcome. | [sk028-agent-trajectory-evals](https://github.com/Trysac/sk028-agent-trajectory-evals) |
| `llm-judge-calibration` | Design LLM-as-judge rubrics and calibrate them against human labels: agreement (kappa), position and length bias checks, and guidance to revise criteria. | [sk029-llm-judge-calibration](https://github.com/Trysac/sk029-llm-judge-calibration) |
| `genai-otel-instrumentation` | Instrument LLM calls and tool calls with OpenTelemetry GenAI semantic conventions, and validate span names and attributes from exported OTLP JSON. | [sk030-genai-otel-instrumentation](https://github.com/Trysac/sk030-genai-otel-instrumentation) |
| `llm-incident-runbook` | Triage LLM app incidents with a runbook (hallucination, cost spike, rate limit, stuck agent) and write a post-mortem of a failed agent run: timeline, root cause, actions. | [sk031-llm-incident-runbook](https://github.com/Trysac/sk031-llm-incident-runbook) |
| `llm-finops` | Analyze LLM usage and cost from exported logs: cache hit rate, batch candidates, model-per-task fit, budgets and alert thresholds, with exact decimal arithmetic. | [sk032-llm-finops](https://github.com/Trysac/sk032-llm-finops) |

### Languages and frameworks

| Plugin | What it does | Source |
| --- | --- | --- |
| `go-service-patterns` | Review and write production Go services: context propagation, errgroup, graceful shutdown, slog, HTTP timeouts. | [sk033-go-service-patterns](https://github.com/Trysac/sk033-go-service-patterns) |
| `java21-modernize` | Modernize Java 8/11/17 code to Java 21+ safely: records, sealed types, pattern matching, switch expressions, virtual threads. Flags semantic risks before changing code. | [sk034-java21-modernize](https://github.com/Trysac/sk034-java21-modernize) |
| `spring-boot-2to3-migration` | Plan and verify Spring Boot 2 to 3 migrations: javax to jakarta, Java 17, Spring Security 6, Hibernate 6, property renames. Phased plan with checks after each phase. | [sk036-spring-boot-2to3-migration](https://github.com/Trysac/sk036-spring-boot-2to3-migration) |
| `kotlin-server` | Write and review server-side Kotlin: structured concurrency, cancellation, Flow, dispatchers, Ktor and Spring coroutines. | [sk037-kotlin-server](https://github.com/Trysac/sk037-kotlin-server) |
| `dotnet-modern` | Review and modernize C#/.NET 8-10 services: minimal APIs, async/await, DI lifetimes, options pattern, EF Core migrations and N+1 queries. | [sk038-dotnet-modern](https://github.com/Trysac/sk038-dotnet-modern) |
| `rust-async-tokio` | Review async Rust with tokio: blocking calls in the runtime, cancellation safety in select!, locks across await, unbounded channels, backpressure and shutdown. | [sk042-rust-async-tokio](https://github.com/Trysac/sk042-rust-async-tokio) |
| `dotnet-framework-to-net8-migration` | Plan a .NET Framework 4.x to .NET 8 migration project by project: dependency order, package compatibility, API blockers and test gates. Reads csproj, packages.config and sources. | [sk085-dotnet-framework-to-net8-migration](https://github.com/Trysac/sk085-dotnet-framework-to-net8-migration) |

### Data and databases

| Plugin | What it does | Source |
| --- | --- | --- |
| `postgres-explain-review` | Review Postgres SQL and exported EXPLAIN (ANALYZE, JSON/text) plans: seq scans, bad row estimates, missing indexes, sorts and join choices. Works on files only; never connects to a database. | [sk040-postgres-explain-review](https://github.com/Trysac/sk040-postgres-explain-review) |
| `schema-index-design-review` | Review relational schemas (DDL files) and indexes against the queries you provide: missing keys and constraints, redundant or unusable indexes, type choices. Offline, file-based. | [sk073-schema-index-design-review](https://github.com/Trysac/sk073-schema-index-design-review) |
| `ef-core-migrations-review` | Review EF Core migrations and LINQ queries in source files: destructive operations, N+1 patterns, client-side evaluation, missing indexes and AsNoTracking. Static, offline. | [sk074-ef-core-migrations-review](https://github.com/Trysac/sk074-ef-core-migrations-review) |
| `dbt-sql-model-review` | Review dbt projects from files: layering, missing tests and docs, incremental config, SELECT *, costly joins. Offline static check of models and schema.yml. | [sk075-dbt-sql-model-review](https://github.com/Trysac/sk075-dbt-sql-model-review) |
| `mysql-explain-tuning` | Interpret exported MySQL/MariaDB EXPLAIN output (tabular or JSON): full scans, filesort, temporary tables, poor key use; propose indexes and rewrites. Offline. | [sk076-mysql-explain-tuning](https://github.com/Trysac/sk076-mysql-explain-tuning) |
| `redis-cache-design-review` | Review source code that uses Redis as a cache: key naming, missing TTLs, invalidation on writes, stampede risk, unbounded keys. Static, offline; no Redis connection. | [sk077-redis-cache-design-review](https://github.com/Trysac/sk077-redis-cache-design-review) |
| `analytics-tracking-plan` | Create a product analytics tracking plan (events, properties, naming convention) and audit source code against it: unknown events, naming drift, missing or mistyped properties. | [sk078-analytics-tracking-plan](https://github.com/Trysac/sk078-analytics-tracking-plan) |

### Cloud, FinOps and delivery

| Plugin | What it does | Source |
| --- | --- | --- |
| `deploy-plan-rollback` | Generate and validate canary or blue/green deployment plans with traffic steps, metric gates, bake times and explicit rollback criteria, including database migration order. File-only. | [sk048-deploy-plan-rollback](https://github.com/Trysac/sk048-deploy-plan-rollback) |
| `sre-runbooks-slo` | Write incident runbooks and define SLOs; generate Prometheus multi-window burn-rate alert and recording rules from a YAML SLO, with runbook links and validation. File-only, no metrics access. | [sk049-sre-runbooks-slo](https://github.com/Trysac/sk049-sre-runbooks-slo) |
| `finops-savings-plan` | Turn a cloud billing CSV export and a resource inventory file into a prioritized savings plan: rightsizing, reservations, scheduled shutdown, idle resources, with monthly savings estimates. Offline. | [sk079-finops-savings-plan](https://github.com/Trysac/sk079-finops-savings-plan) |
| `iac-cost-impact-review` | Estimate the monthly cost impact of a Terraform plan JSON (terraform show -json) using a local price table: added, changed, removed resources and costly items. Offline. | [sk080-iac-cost-impact-review](https://github.com/Trysac/sk080-iac-cost-impact-review) |
| `backup-dr-restore-runbook` | Write and validate backup and disaster recovery runbooks from an inventory file: RPO/RTO per system, restore steps, test cadence, gaps between backup frequency and RPO. Offline. | [sk081-backup-dr-restore-runbook](https://github.com/Trysac/sk081-backup-dr-restore-runbook) |
| `well-architected-iac-review` | Review Terraform and Bicep files against reliability, security and cost pillars: single points of failure, missing backups, public exposure, unencrypted storage, oversized resources. Offline. | [sk082-well-architected-iac-review](https://github.com/Trysac/sk082-well-architected-iac-review) |
| `helm-chart-review` | Review Helm charts from files or rendered output: values design, template hygiene, resource limits, security context, probes, image tags. Offline; no cluster access. | [sk083-helm-chart-review](https://github.com/Trysac/sk083-helm-chart-review) |
| `gitlab-azure-pipelines-optimizer` | Optimize GitLab CI and Azure Pipelines YAML: add caching, parallel jobs, rules/path filters, interruptible runs and shallow clones. Static review of pipeline files, offline. | [sk084-gitlab-azure-pipelines-optimizer](https://github.com/Trysac/sk084-gitlab-azure-pipelines-optimizer) |
| `cloud-finops-iac-pack` | Orchestrates a cloud cost and infrastructure review: savings plan, IaC cost impact, backup and DR runbook, Well-Architected IaC review and Helm chart review. | [sk100-cloud-finops-iac-pack](https://github.com/Trysac/sk100-cloud-finops-iac-pack) |

### Product and engineering management

| Plugin | What it does | Source |
| --- | --- | --- |
| `technical-due-diligence` | Run an offline technical due diligence on a local repo: debt hotspots, dependency and test health, bus factor from git history, and a continuity cost range with stated assumptions. | [sk059-technical-due-diligence](https://github.com/Trysac/sk059-technical-due-diligence) |
| `build-vs-buy-decision` | Compare build, buy and open-source options with 3-year TCO, risks and exit criteria from an options file, and write a decision memo. Arithmetic is deterministic with stated assumptions. | [sk060-build-vs-buy-decision](https://github.com/Trysac/sk060-build-vs-buy-decision) |
| `saas-pricing-unit-economics` | Compute gross margin, CAC/LTV and plan structure for a technical product from real infra and LLM costs in a costs file. Exact decimal math; all assumptions listed in the output. | [sk061-saas-pricing-unit-economics](https://github.com/Trysac/sk061-saas-pricing-unit-economics) |
| `design-doc-rfc-review` | Review a design doc or RFC in Markdown: alternatives, risks, migration and rollback plan, success criteria, open questions and ownership. Reports gaps with section references. File-only. | [sk062-design-doc-rfc-review](https://github.com/Trysac/sk062-design-doc-rfc-review) |
| `dora-delivery-metrics-review` | Compute DORA metrics (lead time, deploy frequency, change failure rate, recovery time) from provided CSV files, interpret the bands and propose actions. Offline; the user exports the data. | [sk063-dora-delivery-metrics-review](https://github.com/Trysac/sk063-dora-delivery-metrics-review) |
| `release-notes-for-stakeholders` | Turn a git log and ticket export into customer-facing release notes and an executive summary, grouped by impact with plain language and flagged breaking changes. File-only. | [sk064-release-notes-for-stakeholders](https://github.com/Trysac/sk064-release-notes-for-stakeholders) |
| `prd-acceptance-criteria-verifiable` | Convert a PRD into user stories with Given/When/Then acceptance criteria, flagging vague terms and untestable requirements. Each criterion is checked for an observable outcome. File-only. | [sk065-prd-acceptance-criteria-verifiable](https://github.com/Trysac/sk065-prd-acceptance-criteria-verifiable) |
| `strangler-refactor-plan` | Break a large legacy refactor into small verifiable steps using the strangler pattern: seams, facades, parallel runs and rollback points. Reads Java sources to rank coupling. | [sk089-strangler-refactor-plan](https://github.com/Trysac/sk089-strangler-refactor-plan) |

### Mobile and frontend

| Plugin | What it does | Source |
| --- | --- | --- |
| `eaa-wcag-conformance-report` | Audit HTML and templates against WCAG 2.2 AA and produce a per-criterion conformance report plus an accessibility statement draft for EAA. Not legal advice. | [sk066-eaa-wcag-conformance-report](https://github.com/Trysac/sk066-eaa-wcag-conformance-report) |
| `i18n-extraction-audit` | Audit i18n readiness: hardcoded UI strings, concatenation, manual plurals, fixed date/currency formats, missing or mismatched translation keys. | [sk067-i18n-extraction-audit](https://github.com/Trysac/sk067-i18n-extraction-audit) |
| `android-compose-review` | Review Jetpack Compose code: recomposition, state hoisting, side effects, lifecycle-aware collection, lazy lists and accessibility. | [sk068-android-compose-review](https://github.com/Trysac/sk068-android-compose-review) |
| `swiftui-ios-review` | Review SwiftUI/iOS code: property wrappers and state, Swift 6 concurrency (MainActor, Sendable), view body performance and list identity. | [sk069-swiftui-ios-review](https://github.com/Trysac/sk069-swiftui-ios-review) |
| `mobile-store-release-gate` | Pre-submission gate for App Store and Google Play: privacy manifest, permission strings, manifest flags, listing metadata limits and policy checklist. Not legal advice. | [sk070-mobile-store-release-gate](https://github.com/Trysac/sk070-mobile-store-release-gate) |
| `flutter-app-review` | Review Flutter code: widget composition, setState scope, lazy lists, controller disposal, async context safety and Semantics. | [sk071-flutter-app-review](https://github.com/Trysac/sk071-flutter-app-review) |
| `web-perf-budget-review` | Review web performance from an exported Lighthouse JSON and page HTML: page weight, images, fonts, render-blocking resources, LCP candidates, and propose a performance budget. | [sk072-web-perf-budget-review](https://github.com/Trysac/sk072-web-perf-budget-review) |
| `mobile-launch-pack` | Routes mobile app work: reviews Compose, SwiftUI or Flutter code, then runs a store release gate for privacy, permissions and metadata. | [sk098-mobile-launch-pack](https://github.com/Trysac/sk098-mobile-launch-pack) |
| `a11y-i18n-pack` | Orchestrates frontend release readiness: i18n extraction audit, WCAG 2.2 and European Accessibility Act conformance report, and web performance budget, ordered so fixes do not conflict. | [sk099-a11y-i18n-pack](https://github.com/Trysac/sk099-a11y-i18n-pack) |

## Scope

- Every plugin contains one skill, copied (vendored) from the `skill/<name>/` folder of its source repository, so the marketplace works without fetching anything else. Each plugin's `homepage` points to the source repository.
- These are the lite editions. Skills that run a script use Python 3 or POSIX shell and awk only, and read only the files you point them at; check each skill's `SKILL.md` for its exact scope and limits.
- Some skills are review aids, not guarantees. The EU AI Act and personal-data skills are not legal advice.
- Plugins start at version `0.1.0`.

## Repository layout

```text
.claude-plugin/marketplace.json   marketplace catalog
plugins/<name>/.claude-plugin/plugin.json
plugins/<name>/skills/<name>/SKILL.md   (plus references/ and scripts/)
scripts/validate.py               local consistency check
```

## Validate locally

```sh
python3 scripts/validate.py
claude plugin validate .
```

`scripts/validate.py` uses only the Python standard library. It checks that `marketplace.json` is valid, that every referenced plugin exists with a matching `plugin.json`, and that every `SKILL.md` has `name` and `description` frontmatter.

## Author

José Miguel Gómez - [josemiguelgomez.dev](https://josemiguelgomez.dev) - [GitHub @Trysac](https://github.com/Trysac)

## License

[MIT](LICENSE)
