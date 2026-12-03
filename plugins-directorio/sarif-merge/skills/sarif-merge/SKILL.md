---
name: sarif-merge
description: "Merge SARIF 2.1.0 logs from several scanners into one de-duplicated log and mark results new, unchanged or absent versus a baseline. Claude does this by reading the files, so it suits small and medium logs. Use when the user has several .sarif files or asks what a scan newly introduced."
---

# sarif-merge

Combine SARIF 2.1.0 files from different scanners into one log, and compare a scan with a previous one. Claude reads the files and applies the merge rules by reasoning; nothing is executed and the input files are never edited.

## When to use

- The user has two or more `.sarif` files (for example SAST, secrets and dependency scanners) and wants a single log.
- The user asks which findings are new compared with an earlier scan (baseline).
- A reviewer needs to know whether a scan introduced new results.

## Procedure

1. Locate the input files and confirm each one is SARIF 2.1.0 (`"version": "2.1.0"`). Reject other versions and invalid structure (see the validation table in [references/merge-rules.md](references/merge-rules.md)). If the files are too large to read reliably (more than a few hundred results), say so instead of guessing.
2. Merge, following the rules in the reference: group runs by tool driver name and version; merge rule tables (first definition of an id wins); work out each result's rule id (`ruleId`, else `rule.id`, else the rule at `ruleIndex`); identify duplicates by the result key (rule id plus `partialFingerprints.primaryLocationLineHash` when present, otherwise rule id, normalised file URI, start line and message text); keep the first result per key; recompute every `ruleIndex`; drop run-level `artifacts` and remove `artifactLocation.index`.
3. Add `properties.sarifMerge = {inputResults, duplicates}` to each output run and sort runs by (name, version).
4. Baseline comparison (when the user gives a baseline): merge both logs, then mark each current result `baselineState` as `unchanged` (key present in the baseline) or `new`; append baseline-only results as `absent`. A tool group missing from the baseline makes all its results `new`.
5. Report counts (input results, duplicates, new, unchanged, absent) and the most relevant new results. Show the merged log, or write it to a new path only if the user asks.

## Limits

- Only SARIF 2.1.0; other versions are rejected.
- The full SARIF schema is not validated, only the structure needed.
- Results without a resolvable rule id are reported as invalid.
- Producing a merged JSON file by hand is reliable only for small and medium logs; for large logs, give the summary counts and the rules, and recommend a deterministic tool.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
