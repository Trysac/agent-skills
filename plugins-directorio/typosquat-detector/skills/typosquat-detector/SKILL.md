---
name: typosquat-detector
description: "Flag PyPI and npm package names that imitate popular packages (homoglyphs, separator tricks, affixes, one-edit typos) and say which rule matched. Claude compares the names by reading them against a popular-names list. Use when the user reviews new dependencies, requirements.txt or package.json entries."
---

# typosquat-detector

Check candidate package names against a list of popular packages and report which rule matched which target. Claude does the comparison by reading; nothing is installed, executed or fetched. It is defensive: use it to stop a suspicious dependency before install.

## When to use

- The user adds or reviews dependencies and wants to know if a name looks like a typo or imitation of a well-known package.
- A pull request touches `requirements.txt`, `pyproject.toml` or `package.json`.
- The user asks whether a specific package name is suspicious.

## Procedure

1. Collect the candidate names (for a dependency file, read only the package names, not versions) and the ecosystem: `pypi` or `npm` (scoped names such as `@scope/pkg` are accepted). Names over 214 characters or with invalid characters are reported and skipped.
2. Normalise: PyPI lowercases and turns every run of `-`, `_`, `.` into one `-`; npm only lowercases.
3. Compare each candidate with every target in the popular list (the built-in list in [references/rules.md](references/rules.md), or one the user supplies). A candidate equal to a target after normalisation is the package itself and is skipped. Per target, report the first rule that matches, in this order:

   | Rule | Matches when |
   |---|---|
   | `homoglyph` | equal to the target after lowercasing and mapping `rn` to `m`, `vv` to `w`, then `0 1 3 5` to `o l e s` |
   | `separator` | equal to the target after removing `-`, `_`, `.` and spaces |
   | `affix` | the target plus a known prefix or suffix (PyPI prefixes `python-`, `py-`, `py`; suffixes `-python`, `-py`, `py`, `-dev`, `-lib`; npm prefixes `node-`, `js-`; suffixes `-js`, `.js`, `js`, `-node`) |
   | `distance` | exactly one edit (insert, delete, substitute, adjacent swap) from the target, both names at least 4 characters |

4. Print each finding as `candidate: rule -> target`, sorted by target. No findings means none of the rules matched.
5. A finding is a reason to look closer, not proof of malice: tell the user to verify the package on the registry (publisher, age, downloads, repository) before installing, and never install the flagged name just to test it.

## Limits

- Only PyPI and npm names.
- The built-in popular list is small (20 PyPI and 15 npm names). A name that imitates a package that is not in the list is not detected; the user can supply a larger list.
- ASCII only: Unicode confusables, dependency confusion with private indexes and malicious code inside correctly named packages are out of scope.
- Edit distance by reading is reliable for short names; double-check borderline cases.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
