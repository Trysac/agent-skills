---
name: openapi-style-lint
description: "Review an OpenAPI 3.0/3.1 document against a small fixed style guide (ten rules, OAS001 to OAS010: operationIds, kebab-case paths, summaries, tags, path parameters, response descriptions, camelCase properties) and propose safe fixes. Claude reads the spec; the original file is never changed unless you ask. Use when reviewing or cleaning an API spec."
license: MIT
---

# openapi-style-lint

Check an OpenAPI document against a small, fixed style guide and fix the mechanical problems safely. Claude applies ten rules (`OAS001` to `OAS010`) by reading the document and proposes four kinds of safe fixes. Nothing is executed.

## When to use

- Reviewing an API spec for naming and documentation consistency.
- Cleaning a generated or hand-written OpenAPI file before sharing it.
- A user asks for camelCase operationIds, kebab-case paths, complete tags or response descriptions.

## Procedure

1. Read the spec (JSON or YAML, OpenAPI 3.0.x or 3.1.x). Operations are found under the methods get, put, post, delete, options, head, patch and trace of each path.
2. Apply the ten rules in [references/rules.md](references/rules.md). Record each finding as `RULE severity pointer message`, where the pointer is an RFC 6901 JSON Pointer; sort by pointer, then rule. Use other severities if the user asks (`error`, `warn`, `off` per rule).
3. Offer the safe fixes as a proposed patch or a corrected copy (for example `openapi.fixed.json`), never by silently editing the original. Show a diff and let the user accept it.
4. Re-review the fixed copy. Whatever remains needs a human decision (see below).

## Rules (summary)

| Rule | Default | Checks |
|---|---|---|
| OAS001 | error | operation has an `operationId` |
| OAS002 | error | `operationId` is camelCase (`^[a-z][a-zA-Z0-9]*$`) |
| OAS003 | warn | literal path segments are kebab-case (`{param}` ignored) |
| OAS004 | error | no trailing slash on a path other than `/` |
| OAS005 | warn | operation has a non-empty `summary` |
| OAS006 | warn | every operation tag appears in the top-level `tags` |
| OAS007 | error | every `{param}` in a path has an `in: path` parameter (path or operation level) |
| OAS008 | error | every response has a non-empty `description` |
| OAS009 | error | `operationId` is unique |
| OAS010 | warn | property names in `components.schemas` are camelCase (nested, `items`, `allOf`, `anyOf`, `oneOf` included) |

## What is fixed and what is not

Safe to fix: OAS004 trailing slash, OAS002 operationId not camelCase, OAS006 tag missing from the top-level `tags`, OAS008 response without a description. Skip a fix that would collide with something that already exists (for example `/users/` is not renamed when `/users` is already defined). Fix order and wording are in the rules reference.

Never fix automatically; propose wording and ask the user: OAS001, OAS003 (renaming a path breaks clients), OAS005, OAS007, OAS009, OAS010. Renaming an operationId or a path can change generated client code; say so.

## Limits

- OpenAPI 3.0.x and 3.1.x only; `$ref` is not resolved (rules look at the document as written).
- Ten fixed rules, no custom rules and no style-guide files.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
