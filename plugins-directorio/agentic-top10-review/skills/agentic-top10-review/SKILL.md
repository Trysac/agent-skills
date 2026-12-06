---
name: agentic-top10-review
description: "Review agent application code against the OWASP Agentic AI Top 10 (not the LLM Top 10): tool misuse, memory poisoning, privilege, goal hijack and inter-agent trust, mapped to repo locations. Use when reviewing an agent application's code for agent-specific security risks."
---

# OWASP Agentic AI Top 10 review

Review autonomous agent source code and configuration against the OWASP Agentic AI Top 10 (taxonomy `OWASP-Agentic-AI-Top-10-2025-v1.0`). Claude reads the code; it does not run it. Use only on code you own or may review.

## When to use

- "Review my agent against the OWASP Agentic Top 10."
- "What agentic risks does this code have?"
- "Map my agent app to risks."
- "Security checklist for autonomous agents."

## When NOT to use

- Classic LLM application risks with no tools or autonomy: review against the OWASP LLM Top 10.
- Designing the security model of an agent that does not exist yet: use agent-threat-model.
- Agent instruction files such as AGENTS.md or CLAUDE.md: use agent-instructions-injection-review.
- MCP server configs and tool surfaces: use mcp-security-review.
- Proving the agent is safe: a clean review is a starting point, not a guarantee.

## Procedure

1. Identify the framework, entry points and configuration files (`agent.yaml`, `.py`, `.go`, `.ts`, `.yaml`, `.yml`, `.json`).
2. Scan each file line by line (skip comment lines) for the patterns in [references/rules.md](references/rules.md), rules SK009-R01 and SK009-R05, which are the high-severity ones.
3. Answer every question of the table in `references/rules.md` for the whole application, citing file and line as evidence or writing "no evidence found".
4. Map each finding and answer to a category AAI01 to AAI10.
5. Prioritize: SK009-R01 (tool approval) and SK009-R05 (unbounded loops) first, then the rest.
6. Propose one mitigation per finding.
7. Emit a summary with category coverage: for each AAI01..AAI10 mark covered by code evidence, answered by questionnaire only, or not assessed.

## Report format

`file:line: RULE [AAIxx] message`, then the coverage table, then mitigations. State that pattern matching covers a subset of the ten categories.

## Limits

Pattern based and heuristic; the questionnaire covers what patterns cannot. Static reading only.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
