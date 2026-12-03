# Starting templates

## cases file (JSON Lines, one case per line)

```
{"id":"pos-1","kind":"positive","prompt":"a request the skill must handle","criteria":["activation"]}
{"id":"neg-1","kind":"negative","prompt":"a near miss it must ignore","criteria":["activation"]}
{"id":"q-1","kind":"quality","prompt":"a request where output quality matters","criteria":["activation","quality"]}
```

Case rules: `kind` is `positive`, `negative` or `quality`; `id` uses letters, digits, dot, dash and underscore and is unique in the file; `criteria` lists the rubric criteria that apply.

## rubric (YAML)

```yaml
criteria:
  - name: activation
    anchors:
      0: activated on a negative case or stayed silent on a positive case
      1: activation matched the expectation
  - name: quality
    anchors:
      0: wrong or missing parts
      0.5: parts present but vague
      1: complete and accurate
```

## results file (JSON Lines, one file per version)

```
{"id":"pos-1","version":"v1","output":"out pos-1","scores":{"activation":1}}
{"id":"q-1","version":"v1","output":"out q-1","scores":{"activation":1,"quality":0.8}}
```

## Comparing two results files

For every case id in the base file and every criterion scored there:
- if the id (or the criterion) has no score in the head file: `MISSING <id> has no result in head` (counts as a failure);
- delta = head score minus base score; delta below -tolerance is `REGRESSION <id> <criterion> base=<b> head=<h> delta=<d>`; delta above +tolerance is `IMPROVED ...`; otherwise unchanged. Default tolerance 0.05 (raise it if the judge is noisy).
Verdict: `regression` if any regression, else `improved` if any improvement, else `unchanged`; print `verdict: <v> (regressions N, improvements N, missing N, tolerance T)`. Release only when there are no regressions and nothing is missing.
