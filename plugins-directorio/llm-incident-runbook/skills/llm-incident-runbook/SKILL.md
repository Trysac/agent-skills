---
name: llm-incident-runbook
description: "Triage LLM app incidents with a runbook (hallucination, cost spike, rate limit, stuck agent) and write a post-mortem of a failed agent run: timeline, root cause and actions. Use when an LLM feature misbehaves in production or an agent run fails."
---

# LLM incident runbook

Triage LLM application incidents (hallucination, cost spike, rate limit, stuck agent) and write a post-mortem of a failed agent run. Claude reads exported transcripts and event logs; it calls no provider and changes nothing in production.

## When to use

- "We have an LLM incident in production."
- "Our token cost spiked."
- "Write the post-mortem for this failed agent run."
- "Reconstruct the agent timeline."
- "We are getting 429 rate limit errors."

## When NOT to use

- Defining SLOs and burn-rate alerts beforehand: use sre-runbooks-slo.
- Incidents in non-LLM infrastructure.
- A sustained cost trend rather than a spike: use llm-finops.
- Systematic evaluation across many transcripts: use agent-trajectory-evals.
- Security incidents such as a leaked key: revoke and rotate first, then follow your security process.

## Procedure

1. Classify the incident with [references/rules.md](references/rules.md): hallucination, cost spike, rate limit or stuck agent.
2. Contain the impact with the immediate mitigations in the matching runbook (rate limit cap, prompt rollback, model fallback).
3. Gather evidence: the JSONL transcript or structured event log (one JSON object per line).
4. Reconstruct the timeline: events in order with `ts`, `type`, `tool`, `strategy`, `status`, `error`, `tokens`, `verified`. Every event needs an ISO timestamp (`YYYY-MM-DDT...`); an event without one makes the log invalid; say so and stop.
5. Apply the anomaly rules SK031-R01 to R05 and report the earliest as the likely root cause (`file:line: RULE message`).
6. Draft the post-mortem: impact, root cause, contributing factors, timeline.
7. SK031-R06: every preventive action needs an owner and a due date.

## Limits

Reads exported logs only. Root cause is a hypothesis until confirmed with the team.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
