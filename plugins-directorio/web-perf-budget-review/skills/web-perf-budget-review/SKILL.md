---
name: web-perf-budget-review
description: "Review web performance from an exported Lighthouse JSON and page HTML: page weight, images, fonts, render-blocking resources and LCP candidates, and propose a performance budget. Use when a page loads slowly or a performance budget is needed from a Lighthouse report."
---

# Web performance budget review

Review web performance from an exported Lighthouse JSON report and the page HTML: page weight, images, fonts, render-blocking resources and LCP candidates, then propose a performance budget. Use only on your own pages. Claude reads files; it runs no browser and uses no network.

## When to use

- A page loads slowly.
- An exported Lighthouse JSON report is available.
- A performance budget is requested.

## When NOT to use

- Running Lighthouse: generate the export first.
- Field data from real users: this uses lab data; check CrUX or RUM for field metrics.
- Backend latency or slow queries: use postgres-explain-review or resilience-review.
- Accessibility findings: use eaa-wcag-conformance-report.
- Native mobile app performance.

## Procedure

1. Ask for or locate the Lighthouse JSON and the page HTML.
2. Read the JSON audits by `id` and compare each `numericValue` with the budgets in [references/rules.md](references/rules.md) (SK072-R01, R06).
3. Read the HTML with the line rules there (SK072-R03, R04, R05); tags are checked as written, so reformat multi-line tags mentally.
4. Walk the checklist for what lines cannot show (images R02, third-party scripts R07).
5. Prioritise fixes by saving: images, fonts, render-blocking resources.
6. Confirm current Core Web Vitals thresholds before publishing a budget (reference at time of writing, unverified: LCP 2.5 s, INP 200 ms, CLS 0.1). INP is not measured in the lab, so Total Blocking Time (TBT) is used and stated.
7. Set each budget to the new measurement plus about 10 percent headroom. Example: measured 1,800,000 bytes gives a budget of 1,980,000.

Report `file:line: RULE message`.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
