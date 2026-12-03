---
name: openapi-diff
description: "Compare two OpenAPI 3.0/3.1 specs (base and head) and classify each change as breaking, warning or info with ten written rules. Claude reads both files and applies the rules. Use when reviewing an API contract change or checking for breaking changes before a release."
license: MIT
---

# openapi-diff

Find out whether a change to an OpenAPI contract breaks existing clients. Claude compares a base spec with a head spec by reading them and labels every difference `breaking`, `warning` or `info` using ten fixed rules. Nothing is executed.

## When to use

- A pull request edits an OpenAPI file and you must say whether clients will break.
- Before a release: list removed operations, new required parameters, narrowed enums.
- A reviewer needs a severity-grouped list of contract changes.

## Procedure

1. Get the two specs: `base` (the released contract) and `head` (the proposed one). For a branch, the user can supply the base from version control (for example by saving `git show origin/main:openapi.json` to a file). JSON or YAML can both be read.
2. Check the version: only OpenAPI 3.0.x and 3.1.x are supported (Swagger 2.0 is out of scope). Local references (`#/...`) only; an external `$ref` means stop and say so.
3. Match paths and operations, then parameters, request bodies and responses as described in [references/rules.md](references/rules.md). Apply each of the ten rules and record every change as `[severity] rule METHOD path: message (json-pointer)`.
4. Report grouped by severity with a summary such as `3 breaking, 1 warning, 2 info`. Explain each breaking change in one sentence from the client's point of view and suggest a non-breaking alternative when one exists (keep the old operation, add an optional parameter, add a new field instead of changing a type).

## Interpreting results

- `breaking`: an existing, correct client can fail: remove or rename an operation, add a required parameter, require a request property, remove a request enum value, remove a response property, narrow a request type or widen a response type.
- `warning`: needs a human look: a removed parameter, a response enum that gained a value (strict clients may reject it), or a changed `allOf`/`oneOf`/`anyOf`/`not`, reported as one warning and not analysed further.
- `info`: backward compatible: a new operation or a new optional parameter.
- A path rename such as `/pets/{petId}` to `/pets/{id}` is not a change: treat every `{name}` as `{}`. A trailing slash does make a different path.

## Limits

State these when they matter to the answer:

- Only OpenAPI 3.0.x and 3.1.x, and only local references.
- Only JSON media types (`application/json` and `+json`) are compared, and only for response statuses present in both specs.
- Response status codes, security schemes, examples and descriptions are not compared.
- Large specs are compared section by section; say which sections were covered.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
