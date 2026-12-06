# OpenTelemetry GenAI semantic conventions (v1.29.0, 2025-02-01)

## Span naming
- Model invocations: `{gen_ai.operation.name} {gen_ai.request.model}` (for example `chat gpt-4o`, `embeddings text-embedding-3-small`).
- Tool executions: `execute_tool {gen_ai.tool.name}` (for example `execute_tool get_weather`).

## Core attributes

| Attribute | Type | Requirement | Operations | Description |
|---|---|---|---|---|
| `gen_ai.operation.name` | string | Required (SK030-R01) | chat, text_completion, embeddings, execute_tool | Operation performed by the span |
| `gen_ai.provider.name` | string | Required (SK030-R02) | all | Provider identifier (openai, anthropic, gcp.gemini) |
| `gen_ai.request.model` | string | Conditionally required (SK030-R03) | chat, text_completion, embeddings | Model requested by the caller |
| `gen_ai.response.model` | string | Recommended | chat, text_completion, embeddings | Model returned by the provider |
| `gen_ai.usage.input_tokens` | int | Recommended (SK030-R05) | chat, text_completion, embeddings | Input token count (integer) |
| `gen_ai.usage.output_tokens` | int | Recommended (SK030-R05) | chat, text_completion | Output token count (integer) |
| `gen_ai.tool.name` | string | Required on tools (SK030-R06) | execute_tool | Identifier of the executed tool |
| `gen_ai.tool.call.id` | string | Recommended | execute_tool | Unique tool invocation id |
| `gen_ai.capture_message_content` | boolean | Opt-in (SK030-R07) | chat, text_completion, execute_tool | Must be true before recording prompts or completions |

## Deprecated attributes (SK030-R04)

| Deprecated | Replacement |
|---|---|
| `gen_ai.system` | `gen_ai.provider.name` |
| `gen_ai.usage.prompt_tokens` | `gen_ai.usage.input_tokens` |
| `gen_ai.usage.completion_tokens` | `gen_ai.usage.output_tokens` |
| `gen_ai.prompt` | `gen_ai.input.messages` (requires opt-in) |
| `gen_ai.completion` | `gen_ai.output.messages` (requires opt-in) |
