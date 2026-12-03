# Typosquat rules

Reference for the procedure in SKILL.md.

## Name validation

- Length at most 214 characters, otherwise report `input_too_large` and skip.
- PyPI: the name must match the PEP 508 name pattern (letters, digits, `.`, `_`, `-`; starts and
  ends with a letter or digit), case-insensitive.
- npm: after lowercasing, an optional `@scope/` plus a name made of lowercase letters, digits and
  `-`, `.`, `_`, `~`.
- Anything else is `invalid_name` (report it and skip); only `pypi` and `npm` are supported.

## Normalisation

- PyPI: lowercase, and every run of `-`, `_`, `.` becomes one `-`.
- npm: lowercase only.

## Rules (applied to the normalised candidate and target)

1. `homoglyph`: lowercase both, replace `rn` with `m` and `vv` with `w`, then `0 1 3 5` with
   `o l e s`; equal results match.
2. `separator`: remove `-`, `_`, `.` and spaces; equal results match.
3. `affix`: the candidate equals the target with one of these added.
   - PyPI prefixes: `python-`, `py-`, `py`. Suffixes: `-python`, `-py`, `py`, `-dev`, `-lib`.
   - npm prefixes: `node-`, `js-`. Suffixes: `-js`, `.js`, `js`, `-node`.
4. `distance`: optimal string alignment distance of exactly 1 (insertion, deletion, substitution
   or adjacent transposition), only when both names have at least 4 characters.

For each target the first matching rule wins. Findings are sorted by target.

## Built-in popular names (a small list)

- PyPI: requests, urllib3, numpy, pandas, boto3, botocore, setuptools, certifi, idna,
  charset-normalizer, python-dateutil, six, packaging, pyyaml, django, flask, cryptography,
  pydantic, typing-extensions, attrs.
- npm: lodash, react, express, chalk, commander, axios, debug, typescript, webpack, moment, uuid,
  yargs, dotenv, vue, jquery.

## Your own list

If the user supplies a larger list of popular or internal names (for example one per line in a file), use it instead of the built-in list for that review.

## Reading results

The review cannot tell a deliberate attack from an
unrelated package that happens to be similar (for example `flask` and `flasky`); a human should
check the registry page before deciding.
