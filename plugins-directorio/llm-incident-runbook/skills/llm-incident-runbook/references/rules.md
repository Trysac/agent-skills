# Incident types and anomaly rules

## Anomaly rules over the event log

| Id | Rule |
|---|---|
| SK031-R01 | The same error repeated more than 3 times in a row (the fourth consecutive event with the same error and the same strategy, or the same tool when no strategy) with no change of strategy. Report once. |
| SK031-R02 | A token spike: an event whose `tokens` exceeds 5 x the median of all positive `tokens` values (median: sort; odd n takes the middle, even n the mean of the two middle values; show it). |
| SK031-R03 | An ignored tool error: a tool event with an error or `status` of error, whose next event is not of type retry, fallback, error_handler, abort or verify and is not the same tool again. Report at the next event. |
| SK031-R04 | An inter-event pause over 300 seconds. |
| SK031-R05 | A `final` event with no earlier `verify` event and no `verified: true`. |
| SK031-R06 | A post-mortem action without an owner or a due date. |

## 1. Hallucination or unverified final answer (R03, R05)
- Symptoms: fabricated facts, broken citations, answers after a failed retrieval call.
- Containment: roll back the system prompt or retrieval threshold to the last known good version; enable strict verification before final responses.
- Evidence: ignored tool errors (R03) and finals without a prior verify (R05).

## 2. Cost spike or token explosion (R02)
- Symptoms: sudden surge of tokens per run or context-window overflow errors.
- Containment: enforce `max_tokens` per step and cap the total run budget; truncate oversized tool outputs before appending them to history.
- Evidence: the step where tokens exceeds 5x the median (R02).

## 3. Rate limit or 429 storm (R01)
- Symptoms: high failure rate with HTTP 429 or quota exhaustion.
- Containment: exponential backoff with jitter; route overflow to a secondary provider or fallback model tier.
- Evidence: repeated identical 429 errors without a change of strategy (R01).

## 4. Stuck agent or excessive pause (R01, R04)
- Symptoms: runs hang or loop on the same tool call.
- Containment: a per-step timeout and a maximum iteration count; terminate runs that repeat the same tool error more than 3 times.
- Evidence: pauses over 300 s (R04) or repeated error loops (R01).

## Post-mortem skeleton
Impact; root cause; contributing factors; timeline (timestamp, event, note); actions (action, owner, due date).
