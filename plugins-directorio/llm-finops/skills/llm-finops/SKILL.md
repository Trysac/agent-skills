---
name: llm-finops
description: "Analyze LLM usage and cost from exported logs: cache hit rate, batch candidates, model-per-task fit, budgets and alert thresholds, with shown decimal arithmetic. Use when a team needs to cut or forecast LLM API spend from exported usage logs."
---

# LLM FinOps

Analyze LLM usage and cost from exported logs and a dated price table you provide: token waste, prompt cache misses, batch candidates, oversized models, retries and budgets. Claude computes the money by hand with exact decimal arithmetic and must show every step. Claude reads the files you point it at and calls no provider.

## When to use

- "Analyze the LLM spend in this exported log."
- "Are we taking advantage of prompt caching?"
- "Which tasks can move to the Batch API or a cheaper model?"
- "Define budgets and alert thresholds per feature."

## When NOT to use

- Cloud infrastructure spend: use finops-savings-plan or iac-cost-impact-review.
- Pricing your own SaaS product: use saas-pricing-unit-economics.
- Real-time budget enforcement: this skill proposes thresholds; it does not block requests.
- A cost spike happening now: triage with llm-incident-runbook, then analyze here.
- Logs without token counts or model names: export richer logs first.

## Inputs

- Usage log columns: `timestamp,model,feature,input_tokens,output_tokens,cached_tokens,latency_ms,prompt_prefix,interactive,attempt,request_id`.
- Price table `prices.csv`: `model,input_per_million,output_per_million,cached_input_per_million,batch_discount_ratio,effective_date`. Prices are per million tokens. Always state the effective date used; never use prices from memory.

## Procedure

1. Map the columns. Skip the header row and blank lines.
2. SK032-R06: for every log row whose model has no price row, report `logs.csv:LINE: SK032-R06 model X has no price entry` and stop the money analysis for that model; ask the user for the price.
3. Compute the cost of each call and per model and feature with the formulas below. Show a table (calls, tokens, cost).
4. Apply the rules from [references/rules.md](references/rules.md) (SK032-R01 to R06) and the savings checklist in it.
5. Estimate each saving with the formulas, showing arithmetic, and rank by saving size and low risk.
6. Propose budgets and alerts (see the end of `references/rules.md`) and confirm the numbers with the user.

## Formulas (exact decimals, show each step)

- uncached = max(input_tokens - cached_tokens, 0).
- If the price table lacks a cached price, use cached price = input price x 0.25 (state this assumption).
- call cost = (uncached x input_price + cached x cached_price + output_tokens x output_price) / 1,000,000.
- Cache hit rate of a feature = sum(cached_tokens) / sum(input_tokens).
- Totals: sum the call costs; keep at least 6 decimals until the final rounding to cents.

### Worked example

Prices (per million): input 3.00, output 15.00, cached 0.30. One call: input 10000 of which 8000 cached, output 500.
- uncached = 10000 - 8000 = 2000
- cost = (2000 x 3.00 + 8000 x 0.30 + 500 x 15.00) / 1,000,000 = (6000 + 2400 + 7500) / 1,000,000 = 0.0159
- Cache hit rate = 8000 / 10000 = 80%.
A feature with 5000 input tokens, 0 cached and a repeated prefix has a hit rate of 0%, below 30%: finding SK032-R01.

## Limits

Only as accurate as the exported logs and the dated prices. Report cost ranges when assumptions are used.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
