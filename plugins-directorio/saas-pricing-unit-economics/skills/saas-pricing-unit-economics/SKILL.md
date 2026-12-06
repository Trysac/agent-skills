---
name: saas-pricing-unit-economics
description: "Compute gross margin, CAC, LTV and plan structure for a technical product from real infrastructure and LLM costs in a costs file, with shown decimal arithmetic and listed assumptions. Use when pricing a technical product or checking its margin, CAC and LTV."
---

# SaaS pricing and unit economics

Compute gross margin, LTV, CAC payback and plan structure for a technical product from real infrastructure and LLM costs. Claude does the arithmetic by hand in exact decimals, shows every step and lists every assumption. All figures are projections from those assumptions.

## When to use

- "At what price do I sell this?"
- "Compute the margin with my LLM costs."
- "LTV and CAC of my product."
- "Design the Free, Pro and Team plans."
- A costs file such as `costs.yaml` is present.

## When NOT to use

- Optimizing LLM token spend itself: use llm-finops.
- Cutting cloud commitments: use finops-savings-plan.
- Market research or competitor pricing: no market data is used.
- Build, buy or adopt decisions: use build-vs-buy-decision.
- Revenue forecasts for investors: outputs are unit economics, not a financial model.

## Procedure

1. Collect fixed costs, per-user costs and token usage in the costs file format in [references/formulas.md](references/formulas.md). Ask for any missing figure; never invent one.
2. Check the file against the rules SK061-R01 (margin below threshold), R02 (plan without usage cap), R03 (churn missing), R06 (LLM cost omitted, assumed 0) and R07 (currency not declared). Report `file:line: RULE message`; plan findings point at the line of its `- name:`.
3. Compute per-plan figures with the formulas, in exact decimal arithmetic, showing each step.
4. Compute CAC payback and LTV, and the LTV/CAC ratio.
5. Try a high-usage and a low-usage case (checklist in `references/formulas.md`).
6. Point out plans with negative margin and recommend usage caps and prices.
7. State that every number is a projection and list all assumptions.

## Limits

No market research, competitor prices, taxes or accounting. Use only on your own product data.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
