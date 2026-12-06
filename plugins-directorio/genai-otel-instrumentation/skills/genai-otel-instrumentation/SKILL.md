---
name: genai-otel-instrumentation
description: "Instrument LLM calls and tool calls with OpenTelemetry GenAI semantic conventions and validate span names and attributes from exported OTLP JSON. Use when adding observability to an LLM application."
---

# GenAI OpenTelemetry instrumentation

Instrument LLM calls and tool calls with OpenTelemetry GenAI semantic conventions (v1.29.0, 2025-02-01) and validate exported OTLP JSON. Claude reads the code and the export; it does not need a running service.

## When to use

- "Instrument my LLM calls with OpenTelemetry."
- "Add spans for tool calls."
- "Do my attributes comply with the GenAI semantic conventions?"
- "Validate this OTLP export."

## When NOT to use

- Cost analysis of LLM usage: use llm-finops.
- Setting up the collector, backend or dashboards.
- Personal data in prompts captured in spans: use pii-in-logs-review.
- Evaluating answer quality: use skill-evals or agent-trajectory-evals.
- Live validation against a running service.

## Procedure

1. Detect the language and the existing OpenTelemetry tracing setup.
2. Locate every model chat or completion call and every tool execution handler.
3. Name spans and set attributes following [references/attributes.md](references/attributes.md): `{operation} {model}` for model calls, `execute_tool {tool_name}` for tools.
4. Privacy by default: never record prompt or completion contents unless the user explicitly opts in with `gen_ai.capture_message_content=true`.
5. Export a sample trace to a local OTLP JSON file.
6. Validate the export by reading it:
   - It must be non-empty with balanced braces; otherwise stop and report malformed JSON.
   - SK030-R01: span has no `gen_ai.operation.name`.
   - SK030-R02: span has no `gen_ai.provider.name`.
   - SK030-R04: a deprecated attribute is present (`gen_ai.system`, `gen_ai.usage.prompt_tokens`, `gen_ai.usage.completion_tokens`); report the line and the replacement.
   - Check the remaining rules (R03, R05, R06, R07) from the table by reading each span.
7. Fix findings and record the conventions version. Output `file:line: RULE message`.

## Limits

Reads exported JSON only; semantic conventions can change, so state the version used.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
