# LLM FinOps rules and savings checklist

## Rules

| Id | Finding | Detection |
|---|---|---|
| SK032-R01 | Low prompt cache hit rate | A feature whose input is repeated (the same `feature` plus `prompt_prefix` appears at least twice) and whose cache hit rate is below 30%. Report at the first row of the feature with the percentage. |
| SK032-R02 | Batch candidate | Rows with `interactive` false (nightly summaries, digests, backfills, offline evaluations). Estimated saving: their cost x the batch discount (default 50%, or the table's `batch_discount_ratio`; ask the user if its meaning is unclear). |
| SK032-R03 | Oversized model | A frontier model (input price at least 2.00 or output price at least 8.00 per million) whose average output is 60 tokens or fewer (classification, routing, tagging). Suggest a compact model. |
| SK032-R04 | Duplicate retries | Rows with `attempt` greater than 1, or a repeated `request_id`. Count and cost the duplicated calls. |
| SK032-R05 | Budget missing or stale | A feature has no budget or alert threshold, or prices have no `effective_date`. |
| SK032-R06 | Unpriced model | A model in the log with no row in the price table. |

## Savings checklist

1. Prompt cache (R01): put static system instructions, tool definitions and shared reference documents at the start; move timestamps, user ids and dynamic text to the end; target a hit rate of at least 30% on features with repeated prefixes.
2. Batch (R02): move `interactive=false` jobs to batch endpoints.
3. Right-sizing (R03): evaluate compact models on classification, routing and tagging.
4. Retries (R04): remove duplicate retry calls; keep every active model in the price table with an explicit `effective_date` (R05, R06).

## Budgets and alert thresholds (proposal to confirm with the user)

- Monthly budget per feature = observed monthly cost x (1 + headroom), headroom chosen with the user.
- Alerts at 50%, 80% and 100% of the budget, plus an alert when the daily cost exceeds 2 x the trailing daily average (suggested defaults; show the arithmetic with the user's numbers).
