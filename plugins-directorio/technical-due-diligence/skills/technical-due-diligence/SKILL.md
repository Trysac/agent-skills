---
name: technical-due-diligence
description: "Run a technical due diligence on a local repo: debt hotspots, dependency and test health, bus factor from git history, and a continuity cost range with stated assumptions and shown arithmetic. Use when inheriting or acquiring a codebase and its technical risk must be assessed."
---

# Technical due diligence

Offline technical due diligence of a local repository: debt hotspots, dependency and test health, bus factor from git history, and a continuity cost range with stated assumptions. Use only on code you own or are entitled to review. It is not a legal, IP or valuation review and not an in-depth security audit.

## When to use

- "Do a technical due diligence of this repo."
- "We inherited this code; what is the risk?"
- "What is the bus factor?"
- "Estimate the cost of maintaining it."
- A local repository with git history.

## When NOT to use

- Repos without git history: bus factor and churn will be missing.
- Known CVEs in dependencies: run a vulnerability scanner.
- Choosing between building and buying a replacement: use build-vs-buy-decision.
- A valuation or legal opinion.
- Planning the incremental rewrite: use strangler-refactor-plan.

## Procedure

1. Confirm the scope and the acquisition context (what is bought, deadline, budget).
2. Bus factor (SK059-R01): from the non-merge commit authors (lower-cased), count commits per author. Never print author names. Show the arithmetic.
3. Walk through the checklist in [references/checklist.md](references/checklist.md): activity, tests, dependencies, size, README and build, secrets (paths only), license.
4. Inspect the flagged files with the user.
5. Turn findings into risks with a severity (high, medium, low) and a suggested fix.
6. Estimate the continuity cost as a range using the formula below.
7. Recommend one of: buy, buy with conditions, do not buy.

## Bus factor rule and formula

Let total = non-merge commits, best = commits by the top author. If best x 2 >= total, report `.git:1: SK059-R01 bus factor is 1: the top author wrote best of total commits`. Otherwise state that the bus factor is above 1.
Example: best 620 of total 1000: 620 x 2 = 1240 >= 1000, so the bus factor is 1. best 300 of 1000: 600 < 1000, so it is above 1.

## Cost range formula

cost = sum over risks of (remediation hours x hourly rate) + annual maintenance hours x hourly rate. Give a low and a high case by varying hours (and rate if uncertain). Example: three risks of 40, 80 and 120 hours at a rate of 80 give 240 x 80 = 19200 at the base case; with hours at 0.75x and 1.5x the range is 14400 to 28800. State every assumption; never give a single number.

## Rules

Never print secret values, only paths. No network access. Heuristics only.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
