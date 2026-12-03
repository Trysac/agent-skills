---
name: dead-code-finder
description: "Find dead Python code (unused imports, functions, classes, methods, module variables and unreachable statements) with a fixed confidence per kind. Claude reads the source and searches for references; nothing is imported or executed. Use when the user asks to find, audit or clean up unused or dead code in a Python project."
---

# Dead code finder

Name-based whole-program review of Python source. Claude reads the files and searches for references with Grep; the code is never imported or executed.

## When to use

- The user asks which functions, classes, methods or imports are unused.
- Before a refactor or release, to list removal candidates in a package.
- To check a pull request did not leave unreachable statements behind.

## Procedure

1. Pick the paths to review (a package directory or `.py` files). Scan tests together with the source so test-only usage counts as a reference. Skip `.venv`, `.git`, `__pycache__`. State clearly what was not covered if the tree is very large.
2. Collect definitions with Glob and Grep (`^def `, `^class `, `    def `, module-level assignments `^[A-Za-z_][A-Za-z0-9_]* *=`, `^import `, `^from .* import `). Read files that look suspicious in full.
3. For each definition decide, with the rules in [references/rules.md](references/rules.md):
   - `unused_import` (confidence 90): the imported name is never loaded elsewhere in the same file and is not in that module's `__all__`.
   - `unused_function` / `unused_class` / `unused_method` / `unused_variable` (confidence 60): the name appears nowhere else in the scanned set. Grep the name as a whole word across all scanned files. Any `Name`, attribute (`x.m` references `m`), `from m import name`, or string equal to the identifier (for example in `getattr(obj, "name")` or `__all__`) counts as a reference.
   - `unreachable_code` (confidence 100): the first statement after an unconditional `return`, `raise`, `continue` or `break` in the same block; report once per block.
4. Apply the exemptions in the rules reference (dunder names, `__all__`, test functions and classes in test files, `setUp`/`tearDown`, `typing.overload`, decorated functions and methods, star and `__future__` imports, names the user whitelists).
5. Check findings with [references/review-guide.md](references/review-guide.md): a finding is a candidate, not proof. Names used only through `getattr`, entry points, framework registration, templates, configuration or other languages are not seen.
6. Report the candidates grouped by confidence. Edit files only when the user asks.

## Report format

`module:line: kind 'name' (confidence%)`, sorted by module, line, name. Group by confidence (100, 90, 60). End with counts and a list of files skipped and why. If nothing is found at or above the confidence the user wants (default: all), say "no findings".

## Scope and limits

Python source files only. The review is by name across the scanned set: any attribute access `x.m` keeps every method called `m`. Reference counting by reading is approximate on large codebases; say so when files were sampled. Files that cannot be parsed or decoded are listed as skipped.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
