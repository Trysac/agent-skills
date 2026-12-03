# SARIF merge rules

Reference for the merge procedure in SKILL.md.

## Input validation

| Check | Problem to report |
|---|---|
| Text larger than what can be read reliably (about 50 MiB or a few hundred results) | `input_too_large`: tell the user, do not guess |
| Not valid JSON or nested too deeply | `invalid_json` |
| Top level is not an object, `runs` is not a list, a run/tool/driver is not an object, `tool.driver.name` is empty, `results` is not a list | `invalid_sarif` |
| `version` missing | `invalid_sarif` |
| `version` is not `2.1.0` | `unsupported_version` |
| Too many results to merge by reading (more than a few hundred) | `too_many_results`: tell the user, do not guess |

## Merge

1. Runs are grouped by `(tool.driver.name, semanticVersion or version or "")`.
2. In each group the rule definitions are merged in first-seen order; the first definition of an
   id wins.
3. The rule id of a result comes from `ruleId`, else `rule.id`, else `tool.driver.rules[ruleIndex].id`.
   A result without any rule id is an error.
4. Each result gets a key (below). The first result with a key is kept, later ones count as
   duplicates.
5. `ruleIndex` is recomputed against the merged rule list (removed if the rule has no definition).
6. `artifacts` arrays are dropped and every `artifactLocation.index` is removed.
7. The output run is a copy of the first run of the group with `properties.sarifMerge =
   {inputResults, duplicates}` added. Output runs are sorted by (name, version).
8. An empty input list gives a log with `runs: []`.

## Result key

Compare results using one of these strings as the identity (a hash of it is not needed when comparing by reading):

- With `partialFingerprints.primaryLocationLineHash`: `ruleId|fp|<hash>`
- Otherwise: `ruleId|uriBaseId|uri|startLine|message.text`, where the uri has backslashes turned
  into `/` and a leading `./` removed.

Consequence: two scanners that report the same rule id at the same place with the same message are
duplicates; different rule ids never collapse, even for the same line.

## Baseline (`compare_baseline`)

Both logs are merged first. For each tool group present in the current log:

- result key present in baseline: `baselineState = "unchanged"`
- not present: `"new"`
- baseline-only results are appended with `"absent"` and their rule definitions are copied into the
  rule list.
- a tool group that does not exist in the baseline marks all its results `"new"`.

For a CI-style verdict, the comparison fails only if any result is `new`; `absent` and `unchanged` never fail it.

## Output

JSON with two-space indentation, UTF-8. Show the merged log or write it to a path the user chooses; never overwrite an existing file without asking, and never edit the input files.
