---
name: agent-ci-hardening
description: "Review and harden CI workflows used by coding agents: GITHUB_TOKEN permissions, action pinning by commit SHA, pull_request_target risks and untrusted event data in run steps. Claude reads the workflow files and applies four written rules to GitHub Actions. Use before an agent edits or runs inside a workflow."
---

# Agent CI hardening

Review and harden CI workflows that coding agents read, write or run inside. Claude reads the workflow files and applies four rules (R01 to R04) for GitHub Actions, then gives the fix pattern for each finding. It never runs a pipeline, never calls the network and never looks up what a tag points to.

## When to use

- "Review this workflow before the agent edits it."
- "Why is pull_request_target dangerous here?"
- "Pin all actions and cut the token permissions."
- "Can an issue title run code in this job?"

## Procedure

1. Find the files: `.github/workflows/*.yml` and `*.yaml` under the path the user gave (Glob), or the single workflow file named.
2. Read each file completely. Ignore comment lines (those starting with `#`).
3. Apply the four rules in [references/rules.md](references/rules.md) line by line. Record each hit as `SK006-Rnn file:line message`.
4. Sort the findings by line number within each file.
5. Report in the format below. Fix in this order: R03 (critical), then R04, R02, R01.
6. When the user wants the fixes, show a patched workflow (starting from the template in [references/hardened-workflow.md](references/hardened-workflow.md) if a rewrite is easier). Write the file only if asked.
7. After a fix, re-read the file and re-apply the rules; report "clean" only when no rule hits.

## Rules (summary)

| Id | Flags | Severity |
|---|---|---|
| R01 | no `permissions:` block at top level or in any job, or `permissions: write-all` | warning |
| R02 | `uses:` pinned to a tag or branch instead of a 40-hex commit SHA | warning |
| R03 | `pull_request_target` workflow whose `ref:` or `repository:` points at PR head code | critical |
| R04 | `${{ github.event.* }}` or `${{ github.head_ref }}` expanded inside a `run:` script | error |

Exact detection details (what counts as pinned, which `uses:` are exempt, how multi-line `run:` blocks are scanned) are in [references/rules.md](references/rules.md).

## Report format

```
SK006-R03 .github/workflows/ci.yml:14 pull_request_target checks out code from the pull request
SK006-R02 .github/workflows/ci.yml:20 action actions/checkout@v4 is not pinned to a full commit SHA
RESULT findings
```

Use `RESULT clean` when there are no findings. Add one sentence of fix per finding.

## Good practice to recommend

- Pin to the 40-character SHA and keep the human tag in a trailing comment. Claude cannot look the SHA up offline: ask the user to confirm it from the action's release page.
- Give the workflow `contents: read` and widen per job only where a step needs it.
- Pass event data to scripts through `env:` and quote the shell variable.
- Never give an agent step secrets beyond its own model key.

## Limits

Covers GitHub Actions and rules R01 to R04 only. Detection is by reading text, so unusual YAML (anchors, reusable-workflow inputs) can hide a hit. GitLab CI, Azure Pipelines and Jenkins are not covered by these rules; say so rather than guessing.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
