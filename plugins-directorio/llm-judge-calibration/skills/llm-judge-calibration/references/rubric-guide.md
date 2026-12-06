# Rubric design and calibration checklist

## 1. Per-level anchors (SK029-R05)
- Split multi-dimensional prompts into single-criterion rubrics (separate factuality from tone).
- Prefer 3-point (1, 2, 3) or 5-point (1..5) integer scales with explicit observable criteria at every level.
- Avoid vague adjectives (good, reasonable, adequate); state what must be present or absent in the response.

## 2. Dataset stratification (SK029-R04, SK029-R06)
- At least 30 human-labeled examples.
- No single score level above 90% of the calibration dataset.
- Include adversarial neighbors: long but wrong answers, short but complete answers and borderline middle-score cases.

## 3. Agreement and revision loop (SK029-R01)
- Target Cohen's kappa of at least 0.60 (at least 0.75 for high-stakes release gates).
- When the judge over-scores verbose outputs, add an explicit length-neutral anchor.
- Freeze the rubric version string alongside the calibration report.
