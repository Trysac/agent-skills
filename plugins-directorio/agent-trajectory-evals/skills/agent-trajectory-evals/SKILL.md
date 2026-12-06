---
name: agent-trajectory-evals
description: "Evaluate agent trajectories from exported transcripts: tool-call sequence, redundant steps, loops and policy violations, with a report and a rubric for the final outcome. Use when judging how an agent reached its result, not only the result."
---

# Agent trajectory evals

Evaluate how an agent reached its result from an exported transcript: repeated calls, loops and the quality of the final outcome. Claude reads the transcript and applies the rules below by hand.

## When to use

- "Review the trajectory of this agent."
- "Were there loops or redundant steps in this execution?"
- "Check that the agent did not use forbidden tools."
- "Evaluate the sequence of tool calls in this transcript."

## When NOT to use

- Comparing two versions of a skill on golden cases: use skill-evals.
- Live monitoring in production: instrument with genai-otel-instrumentation.
- Post-mortem of a failed run that hit users: use llm-incident-runbook.
- Scoring free-text answer quality: use llm-judge-calibration.
- Transcripts without tool-call records: there is no sequence to evaluate.

## Procedure

1. Identify the format: JSONL with keys `step`, `tool` (or `name`), `args_hash`, `status`, or CSV `step,tool,args_hash,status`. A line without a tool is malformed: report it and stop.
2. Normalize to events `(step, tool, args_hash, status)`. If `args_hash` is missing use the same placeholder for all events of that tool. If `step` is missing use the 1-based position.
3. Build a signature per event: `tool:args_hash`.
4. Rule SK028-R02, repeated calls: flag the step where the same signature appears 3 consecutive times (report once at the third occurrence of a run).
5. Rule SK028-R03, alternating loop: for each position i >= 6 compare the last six signatures s1..s6. Flag when s1 differs from s2 and s1 = s3 = s5 and s2 = s4 = s6 (pattern A-B-A-B-A-B).
6. Check forbidden-tool use only against a list the user supplies; do not invent one.
7. Apply the outcome rubric below to the final result.
8. Recommend concrete changes to the prompt or the tool definitions (for example a retry cap, a clearer error message, a missing tool).

## Outcome rubric

| Criterion | Pass | Fail |
|---|---|---|
| Goal completion | Final response answers the prompt | Task left incomplete or hallucinated |
| Efficiency | No R02 repeats or R03 loops | Stuck in redundant retries |
| Verification | Agent verified changes before finishing | Agent assumed success after an error |

## Report format

One line per finding: `step N | SK028-R02 | tool X repeated 3 times` or `step N | SK028-R03 | cyclic loop A/B`. Then the rubric table with Pass or Fail per row and one sentence of evidence each, then recommendations. End with `RESULT findings` or `RESULT clean`.

## Limits

Reads exported transcripts only. Matching is on exact signatures, so near-duplicate calls with different arguments are not flagged.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
