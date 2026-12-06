---
name: llm-judge-calibration
description: "Design LLM-as-judge rubrics and calibrate them against human labels: Cohen's kappa agreement, position and length bias checks, and guidance to revise criteria, with shown arithmetic. Use when building or validating an LLM judge."
---

# LLM judge calibration

Design LLM-as-judge rubrics and check whether judge scores agree with human labels before trusting automated evaluations. Claude computes agreement and Cohen's kappa by hand from exported label files and must show the arithmetic; it never calls a model provider.

## When to use

- "Design a rubric for an LLM judge."
- "Does my judge agree with human labels?"
- "Check position or length bias in judge outputs."
- "Compute Cohen's kappa between judge and human raters."

## When NOT to use

- No human labels yet: collect a labeled sample first.
- Building the golden case set and regression comparison: use skill-evals.
- Evaluating tool-call trajectories deterministically: use agent-trajectory-evals.
- Running the judge model.
- Choosing a model or cutting judge cost: use llm-finops.

## Procedure

1. Define the task and write rubric criteria with explicit anchors per score level ([references/rubric-guide.md](references/rubric-guide.md)).
2. Collect at least 30 human-labeled examples in `labels.csv` (`id,criterion,label`, integer labels).
3. Run the judge and record `judgments.csv` (`id,criterion,score,order,length`).
4. Compute the statistics below. Match rows by (id, criterion); use only the first judgment per key; ignore blank and `#` lines. A row with a missing id or criterion or a non-integer score is an input error: report it and stop.
5. Apply the rules and report.
6. Inspect disagreements, rewrite ambiguous anchors and repeat until kappa is at least 0.60.
7. Bias checks: using the `order` and `length` columns, compare the mean (judge minus human) difference between first and second position and between long and short answers; a consistent gap of one level or more is a bias to fix with explicit order-neutral and length-neutral anchors.

## Formulas (show each number)

- n = number of matched (id, criterion) pairs.
- Observed agreement po = exact matches / n.
- For each level L: h_L = human count of L, j_L = judge count of L.
- Expected agreement pe = sum over levels of (h_L / n) x (j_L / n).
- kappa = (po - pe) / (1 - pe). If pe is 1: kappa = 1 when po is 1, otherwise 0.

### Worked example (n = 10, levels 1 to 3)

Human: 1,1,2,2,2,3,3,3,3,2. Judge: 1,2,2,2,3,3,3,3,2,2.
- Matches: positions 1, 3, 4, 6, 7, 8 and 10 = 7, so po = 7 / 10 = 0.70.
- Human counts: 1 -> 2, 2 -> 4, 3 -> 4. Judge counts: 1 -> 1, 2 -> 5, 3 -> 4.
- pe = (0.2 x 0.1) + (0.4 x 0.5) + (0.4 x 0.4) = 0.02 + 0.20 + 0.16 = 0.38.
- kappa = (0.70 - 0.38) / (1 - 0.38) = 0.32 / 0.62 = 0.5161.
Result: kappa below 0.60 gives SK029-R01; n = 10 is below 30 gives SK029-R04.

## Rules

- SK029-R01: kappa below 0.60 (report kappa and simple agreement with four decimals).
- SK029-R04: fewer than 30 matched examples.
- SK029-R06: degenerate label distribution: a single human level holds more than 90% of the examples.
- Calibrated: kappa at least 0.60, n at least 30, no degenerate distribution (print `OK calibrated n=... simple_agreement=... kappa=...`).

## Limits

Kappa depends on the label distribution; for high-stakes release gates aim for 0.75 or more.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
