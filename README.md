# agent-skills

A Claude Code plugin marketplace with the lite editions of 40 Agent Skills by [José Miguel Gómez](https://josemiguelgomez.dev) ([@Trysac](https://github.com/Trysac)). Each skill is a `SKILL.md` folder with its references and, where it has one, a standard-library script. Each skill is its own plugin, so you install only the ones you need.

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
| `skill-supply-guard` | Audit a third-party SKILL.md folder before installing: prompt injection, exfiltration, env reads, network plus local files, obfuscation, dangerous scripts. | [sk002-skill-supply-guard](https://github.com/Trysac/sk002-skill-supply-guard) |
| `agent-instructions-injection-review` | Review AGENTS.md, CLAUDE.md and your own skills for indirect prompt injection surfaces and dangerous instructions: hidden text, unbounded autonomy, untrusted content paths. | [sk003-agent-instructions-injection-review](https://github.com/Trysac/sk003-agent-instructions-injection-review) |
| `agent-threat-model` | Build a threat model for an AI agent: assets, tools, trust boundaries, permissions, blast radius, STRIDE adapted to agents. | [sk004-agent-threat-model](https://github.com/Trysac/sk004-agent-threat-model) |
| `mcp-security-review` | Review an MCP server's design and a client's .mcp.json for tool poisoning, confused deputy, SSRF, excessive scopes, token handling and unsafe origins. | [sk005-mcp-security-review](https://github.com/Trysac/sk005-mcp-security-review) |
| `agent-ci-hardening` | Harden CI workflows used by coding agents: GITHUB_TOKEN permissions, action pinning by SHA, pull_request_target risks, untrusted inputs in run steps. | [sk006-agent-ci-hardening](https://github.com/Trysac/sk006-agent-ci-hardening) |
| `agent-sandbox-policy` | Design and validate a sandbox policy for an autonomous agent: allowed paths, commands and network by risk tier, with templates and a validator. | [sk010-agent-sandbox-policy](https://github.com/Trysac/sk010-agent-sandbox-policy) |
| `agent-manifest-lint` | Lint an AI agent manifest (JSON) for least privilege. | [u224-agent-manifest-lint](https://github.com/Trysac/u224-agent-manifest-lint) |
| `owasp-llm-checklist` | Review LLM app code against the OWASP Top 10 for LLM Applications 2025. | [u070-owasp-llm-checklist](https://github.com/Trysac/u070-owasp-llm-checklist) |

### Skills, MCP and context

| Plugin | What it does | Source |
| --- | --- | --- |
| `skill-linter` | Lint agent skill folders (SKILL.md) for frontmatter, name, description limits, trigger cues, body length and broken links. | [u029-skill-linter](https://github.com/Trysac/u029-skill-linter) |
| `skill-trigger-writer` | Write and test skill descriptions that actually trigger: draft the frontmatter description, build positive and negative activation cases, and score them. | [sk021-skill-trigger-writer](https://github.com/Trysac/sk021-skill-trigger-writer) |
| `skill-evals` | Design golden-case evals for a skill or agent, define rubrics, and compare runs of two versions to detect regressions. | [sk027-skill-evals](https://github.com/Trysac/sk027-skill-evals) |
| `skill-context-budget` | Measure per-turn token cost of installed skills, CLAUDE.md/AGENTS.md and MCP tool definitions, then rank what to trim. | [sk019-skill-context-budget](https://github.com/Trysac/sk019-skill-context-budget) |
| `agent-docs-compressor` | Compress SKILL.md, AGENTS.md and CLAUDE.md without losing instructions: find redundancy, move rare detail into references/ with progressive disclosure, and produce a verifiable diff. | [sk020-agent-docs-compressor](https://github.com/Trysac/sk020-agent-docs-compressor) |
| `mcp-tool-design` | Review and design MCP tools for agents: granularity, names, input schemas, agent-friendly errors, pagination, and consolidating servers with too many tools. | [sk022-mcp-tool-design](https://github.com/Trysac/sk022-mcp-tool-design) |
| `mcp-schema-lint` | Lint a saved MCP tools/list JSON file for invalid tool names, weak descriptions, untyped input schema parameters and token bloat. | [u023-mcp-schema-lint](https://github.com/Trysac/u023-mcp-schema-lint) |
| `a2a-agent-card` | Validate and build A2A protocol Agent Cards (v1.0.0 field rules) with JSON-path issues, media type and URL checks, and the well-known discovery URL. Use when the user writes, reviews or debugs an agent-card.json. | [u124-a2a-agent-card](https://github.com/Trysac/u124-a2a-agent-card) |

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

### Application security and supply chain

| Plugin | What it does | Source |
| --- | --- | --- |
| `sast-rules-mini` | Scan Python code for ten AST security issues: eval/exec, shell=True, pickle, unsafe yaml, weak hashes, disabled TLS, hardcoded secrets, SQL built from strings, mktemp, debug=True. | [u160-sast-rules-mini](https://github.com/Trysac/u160-sast-rules-mini) |
| `secrets-precommit` | Scan files for leaked secrets (cloud, GitHub, Slack, Stripe, Google, AI keys, private keys, high-entropy assignments) with output that never prints the secret. | [u071-secrets-precommit](https://github.com/Trysac/u071-secrets-precommit) |
| `typosquat-detector` | Flag PyPI and npm package names that imitate popular packages (homoglyphs, separator tricks, affixes, one-edit typos) and say which rule matched. | [u256-typosquat-detector](https://github.com/Trysac/u256-typosquat-detector) |
| `sbom-diff` | Compare two CycloneDX 1.4-1.6 JSON SBOMs and report added, removed, upgraded, downgraded components and license changes by purl. | [u069-sbom-diff](https://github.com/Trysac/u069-sbom-diff) |
| `sarif-merge` | Merge SARIF 2.1.0 logs from several scanners into one de-duplicated log and mark results new, unchanged or absent versus a baseline. | [u260-sarif-merge](https://github.com/Trysac/u260-sarif-merge) |

### Privacy and compliance

| Plugin | What it does | Source |
| --- | --- | --- |
| `eu-ai-act-checklist` | Build an EU AI Act (2024/1689 as amended by 2026/1744) obligations checklist for an AI system. | [u190-eu-ai-act-checklist](https://github.com/Trysac/u190-eu-ai-act-checklist) |
| `personal-data-map` | Map personal data in SQL schemas: parse CREATE TABLE, classify columns by name, flag special categories and tables linked to people by foreign keys. | [u287-personal-data-map](https://github.com/Trysac/u287-personal-data-map) |

### APIs, docs and configuration

| Plugin | What it does | Source |
| --- | --- | --- |
| `openapi-diff` | Compare two OpenAPI 3.0/3.1 JSON specs and classify each change as breaking, warning or info with ten rules. | [u057-openapi-diff](https://github.com/Trysac/u057-openapi-diff) |
| `openapi-style-lint` | Lint an OpenAPI 3.0/3.1 JSON document against ten style rules (operationId, kebab-case paths, tags, summaries, response descriptions) and apply safe idempotent autofixes. | [u149-openapi-style-lint](https://github.com/Trysac/u149-openapi-style-lint) |
| `docs-link-check` | Check Markdown docs offline for broken relative links, case-sensitive path mismatches, missing heading anchors and links that escape the root. | [u274-docs-link-check](https://github.com/Trysac/u274-docs-link-check) |
| `dotenv-schema` | Validate .env files against a JSON schema (string, int, bool, enum, url, duration, pattern) and generate a .env.example. | [u275-dotenv-schema](https://github.com/Trysac/u275-dotenv-schema) |

### Backend and infrastructure

| Plugin | What it does | Source |
| --- | --- | --- |
| `spring-boot3-review` | Review Spring Boot 3 backends: @Transactional pitfalls, JPA N+1, Spring Security config, application properties, auth, idempotency and request limits. | [sk035-spring-boot3-review](https://github.com/Trysac/sk035-spring-boot3-review) |
| `zero-downtime-migrations` | Review SQL migration files (Flyway, Liquibase, goose, sqlx) for blocking operations and plan expand/contract changes with no downtime. | [sk039-zero-downtime-migrations](https://github.com/Trysac/sk039-zero-downtime-migrations) |
| `k8s-manifest-review` | Review rendered Kubernetes manifests for resources, probes, securityContext, PDB and RBAC; explain each finding and propose a minimal YAML patch. | [sk045-k8s-manifest-review](https://github.com/Trysac/sk045-k8s-manifest-review) |
| `terraform-plan-review` | Review a terraform show -json plan: flag deletes and replacements, estimate rough monthly cost delta by resource type, surface drift, and give a go/no-go summary. | [sk046-terraform-plan-review](https://github.com/Trysac/sk046-terraform-plan-review) |

## Scope

- Every plugin contains one skill, copied (vendored) from the `skill/<name>/` folder of its source repository, so the marketplace works without fetching anything else. Each plugin's `homepage` points to the source repository.
- These are the lite editions. Skills that run a script use Python 3 or POSIX shell only, and read only the files you point them at; check each skill's `SKILL.md` for its exact scope and limits.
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
