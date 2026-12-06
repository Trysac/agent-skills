---
name: build-vs-buy-decision
description: "Compare build, buy and open-source options with 3-year TCO, risks and exit criteria from an options file, and write a decision memo with stated assumptions. Use when deciding whether to build, buy or adopt open source for a capability."
---

# Build vs buy decision

Replace a long meeting with numbers: a 3-year TCO per option, risks, exit costs and a decision memo for management or finance. Claude does the arithmetic by hand from an options file and must show every step. Use on your own data only; it does not fetch vendor prices, negotiate or analyze contracts.

## When to use

- "Do we build or buy this?"
- "Compare the 3-year TCO."
- "Write the decision memo."
- "What does it cost to leave this vendor?"

## When NOT to use

- Options with no cost data: gather quotes first.
- Assessing a codebase you would inherit: use technical-due-diligence.
- Pricing a product you sell: use saas-pricing-unit-economics.
- Contract or legal review.
- Design review of the chosen build: use design-doc-rfc-review.

## Procedure

1. Define requirements and constraints with the user.
2. Build `options.yaml` (layout below). Every assumption needs a `source`.
3. Check the file rules, reporting `file:line: RULE message`:
   - SK060-R01: a non-do-nothing option has no `maintenance`.
   - SK060-R02: a non-do-nothing option has no `exit_cost`.
   - SK060-R06: no option of kind `do-nothing`.
   - SK060-R07: no `discount_rate` (write `0` if none applies).
   - Manual: R03 assumption without source; R04 `uncertainty_pct` missing; R05 high risk without mitigation.
4. Compute the TCO per option with the formulas below, showing the arithmetic table.
5. Score risks and exit cost for each option.
6. Write the memo from [references/memo-template.md](references/memo-template.md).
7. Name the assumptions that weigh most and say when the decision is not robust (gap between options smaller than the uncertainty).

## Formulas (exact decimals, show each step)

For each option, with horizon N years (default 3) and discount rate r:
- annual = recurring + maintenance (missing values count as 0).
- factor_t = (1 + r)^t for t = 1..N.
- discounted_t = annual / factor_t, rounded half-up to cents each year.
- TCO = upfront + sum of discounted_t (upfront is paid in year 0, yearly costs at the end of each year).
- Nominal = upfront + N x annual.
- Exit cost is reported separately and not added to the TCO.

Rank options by TCO ascending. The `do-nothing` option uses its `recurring` cost and has no upfront.

### Worked example (r = 0.08, N = 3)

Build: upfront 100000, maintenance 20000, exit_cost 30000.
- t1: 20000 / 1.08 = 18518.52
- t2: 20000 / 1.1664 = 17146.78
- t3: 20000 / 1.259712 = 15876.64
- Sum = 51541.94; TCO = 100000 + 51541.94 = 151541.94; nominal = 100000 + 3 x 20000 = 160000.00.

Do nothing: recurring 90000.
- 83333.33 + 77160.49 + 71444.90 = 231938.72; TCO = 231938.72; nominal = 270000.00.

Result: Build is cheaper by 80396.78 over 3 years; exit cost 30000.

## Options file layout

```yaml
discount_rate: 0.08
uncertainty_pct: 20
options:
  - name: Build
    kind: build
    upfront: 100000
    maintenance: 20000
    exit_cost: 30000
  - name: Do nothing
    kind: do-nothing
    recurring: 90000
```

## Checklist

- Requirements written and agreed; at least one option per relevant kind (build, buy, open-source).
- A `do-nothing` option with its recurring cost.
- `discount_rate` stated; every assumption has a source; every high risk a mitigation.

## Limits

Cost and risk only. Results are as good as the inputs; list every assumption in the memo.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
