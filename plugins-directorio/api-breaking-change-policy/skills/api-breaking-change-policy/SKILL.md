---
name: api-breaking-change-policy
description: "Classify API contract changes as breaking, risky or safe and define a deprecation and versioning policy from a change list or OpenAPI snippets. Use when an API contract changes or a deprecation and versioning policy is needed."
---

# API breaking change policy

Classify contract changes that were already detected and draft a deprecation policy. Claude reads a change list or OpenAPI diff snippets and writes one verdict per change. Use on your own APIs only.

## When to use

- "Does this change break the API?"
- "Define how to deprecate an endpoint."
- "Give me a versioning policy with Deprecation and Sunset headers."

## When NOT to use

- Writing API documentation: use api-docs-diataxis.
- Verifying consumers against a provider: use contract-testing-pact.
- Producing the diff itself from two specs: run a diff tool and feed its change list here.
- Agent tool schemas: use mcp-tool-design.
- Customer release notes: use release-notes-for-stakeholders.

## Procedure

1. Get the changes (from a diff tool or by hand) as bullets `- kind | target | key=value`. Ignore lines inside code fences when scanning.
2. Flag removals first: any `remove_field`, `remove_endpoint` or `remove_enum_value` (bullet or JSON `"kind"`) is SK090-R01. Report `file:line: SK090-R01 removal is a breaking change: add a new version or a deprecation period`.
3. Classify every other change with [references/rules.md](references/rules.md).
4. Choose a strategy per breaking change: additive, new version or deprecation period.
5. Write the deprecation calendar and the client notice using the checklist in `references/rules.md`.
6. Deliver the policy and one verdict per change: `change | verdict | rule | strategy`.

## Limits

Classifies changes given to it; it does not detect them. Judgement on "risky" changes depends on client behaviour you may not know.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
