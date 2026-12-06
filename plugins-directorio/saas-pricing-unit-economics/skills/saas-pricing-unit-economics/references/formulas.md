# Formulas, rules and checklist

## Costs file (YAML subset)
```yaml
currency: USD
margin_threshold: 70      # percent, default 70
churn: 0.05               # monthly
cac: 100
infra_fixed: 500
infra_per_user: 2
llm:
  tokens_per_user: 1000000
  price_per_million_tokens: 3
plans:
  - name: Pro
    price: 50
    users: 100
    usage_cap: 1000000
```

## Formulas (show each step)
- Usage per plan = `usage_cap` if present, otherwise `tokens_per_user`.
- LLM cost per user = usage x price per million / 1,000,000.
- Fixed share per user = infra_fixed / total users of all plans.
- Unit profit = price - infra_per_user - LLM cost - fixed share.
- Gross margin % = unit profit / price x 100. For a price of 0, the plan is a finding when unit profit is negative.
- Gross profit per user = (revenue - total cost) / total users.
- LTV = gross profit per user / monthly churn.
- Payback months = CAC / gross profit per user.
- Break-even users = fixed costs / contribution per user.
- Use exact decimals; round only the displayed result, half up.

## Worked example
Price 50, cost 2 + 3 + 5 = 10. Unit profit 40, margin 40 / 50 = 80 percent. LTV = 40 / 0.05 = 800. LTV/CAC = 800 / 100 = 8. Payback = 100 / 40 = 2.5 months.

## Rule checks
- R01: margin below `margin_threshold`.
- R02: plan has no `usage_cap` (usage then falls back to `tokens_per_user`).
- R03: `churn` missing, so LTV cannot be computed.
- R06: LLM tokens or price missing, cost assumed 0.
- R07: `currency` not declared.

## Checklist
- [ ] Currency declared (R07).
- [ ] Monthly churn present (R03).
- [ ] LLM tokens and price present (R06).
- [ ] Every plan has a usage cap (R02).
- [ ] Every plan margin is at or above the threshold (R01).
- [ ] LTV/CAC is at least 3 and payback is at most 12 months.
- [ ] A high-usage and a low-usage scenario were tried.
- [ ] The answer lists every assumption and calls the results projections.
