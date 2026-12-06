---
name: subagent-contracts
description: "Define and validate subagent contracts: inputs, outputs, when to delegate, acceptance criteria and context budget. Use when designing delegation, writing subagent definitions or reviewing multi-agent workflows."
---

# Subagent contracts

Design verifiable contracts before delegating work to subagents: a clear purpose, explicit trigger, typed output schema, verifiable acceptance criteria, bounded token and step budgets, and an explicit tool allowlist. Claude reads the contract YAML files and checks them by hand.

## When to use

- Deciding when a parent agent should delegate a task or keep it local.
- Writing or reviewing a YAML subagent contract.
- Specifying the output schema and acceptance criteria a subagent must satisfy.
- Auditing multi-agent workflows for missing budgets, wildcard tools or overlapping subagents.

## When NOT to use

- A single agent with no delegation: tighten its instructions with agents-md-by-stack or agent-docs-compressor.
- Evaluating how a delegated run went: use agent-trajectory-evals.
- Designing the tool surface: use mcp-tool-design.
- Isolation and permissions of unattended subagents: use agent-sandbox-policy.
- Running or orchestrating the agents.

## Procedure

1. Filter delegation candidates: delegate only tasks that are isolatable, high-volume in intermediate context, or parallelizable.
2. Draft the contract with the template in [references/checklist.md](references/checklist.md).
3. Validate each YAML file (`.yaml`, `.yml`) against SK026-R01 to R06 in the same file. Tab indentation is an input error.
4. Compare purposes across all contracts for duplicates (R06).
5. Fix findings and re-check until none remain. Report `file:line: RULE message`; use line 1 when the key is absent.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
