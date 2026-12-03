---
name: repo-health
description: "Score a local repository on docs, tests, CI, security and maintenance with ten weighted checks and an A-F grade. Claude inspects the files by listing and reading them. Use when the user asks how healthy, complete or well maintained a repository is, or what basics it lacks."
---

# Repo health

Ten weighted checks over a local checkout, combined into a 0-100 score and a grade. Claude lists and reads files (without following symlinks), never runs repository code and makes no network calls.

## When to use

- The user asks for a quick health review of a repository or wants to compare several.
- Before open-sourcing or handing over a project: is there a license, security policy, tests, CI?
- To set a minimum score in a review checklist.

## Procedure

1. Get two git facts, if the folder is a git repository: the tracked file list (`git ls-files`) and the date of the last commit (`git log -1 --format=%cI`). Run them only if the user allows it, or ask the user to paste them. If the folder is not a git repository, SEC001 and MNT001 are `SKIPPED` and left out of the score.
2. Evaluate the ten checks in [references/checks.md](references/checks.md) with Glob and Read (root files, `.github/`, `docs/`, test files and folders). Do not open files over 1 MiB.
3. Compute the score: `total = (200 * passed + possible) // (2 * possible)`, where `passed` is the weight of passing checks and `possible` is the weight of checks not skipped (round half up; 0 if everything is skipped). Compute each category score (docs, tests, ci, security, maintenance) with the same formula over its own checks. Grade: A at 90 or more, B at 80, C at 70, D at 60, otherwise F.
4. Report the total, grade, per-category scores and one line per check (`PASS`, `FAIL`, `SKIPPED`) with a short reason.
5. Summarize the failing checks by weight, highest first, and say which are quick to fix ([references/interpreting-results.md](references/interpreting-results.md)).
6. Create or edit files only when the user asks.

## Checks at a glance

| Id | Weight | Passes when |
|---|---|---|
| DOC001 | 10 | root README with at least 100 words |
| DOC002 | 10 | root `LICENSE`, `LICENSE.md`, `LICENSE.txt` or `COPYING` |
| DOC003 | 5 | contributing guide at root, `.github/` or `docs/` |
| DOC004 | 10 | `SECURITY.md` at root, `.github/` or `docs/` |
| TST001 | 10 | a test file (`test_*.py`, `*_test.py`, `*_test.go`, `*.test.ts`, `*.spec.ts`) or a `tests` directory |
| CI001 | 10 | a file under `.github/workflows/` or a `.gitlab-ci.yml` |
| CI002 | 5 | a CI file containing `pytest`, `npm test`, `go test`, `tox`, `nox` or `make test` |
| SEC001 | 15 | no tracked file looks like a secret (`.env`, `.env.*`, `*.pem`, `*.key`, `id_rsa`, `id_ed25519`; `.example` and `.sample` names are fine) |
| SEC002 | 10 | Dependabot or Renovate configuration |
| MNT001 | 15 | last commit at most 365 days before today |

## Scope

Presence checks, not quality checks: a license file counts whether or not it is the right license. State which checks were skipped, since that changes the denominator.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
