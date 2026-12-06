---
name: analytics-tracking-plan
description: "Create a product analytics tracking plan (events, properties, naming convention) and audit source code against it for unknown events, naming drift and missing or mistyped properties. Use when defining product analytics events or auditing tracking calls in code."
---

# Analytics tracking plan

Create a product analytics tracking plan and audit source code against it. Claude reads the plan and the code; it sends no events and uses no network. Use on your own code only.

## When to use

- "Define the events and a naming convention for our analytics."
- "Our track() calls have inconsistent names (SignUp, sign_up, signup)."
- "Dashboards show duplicated events."

## When NOT to use

- Personal data in event properties: review consent and logging with dpia-privacy-by-design.
- Configuring an analytics vendor or dashboards.
- Validating events already in the warehouse: the audit reads source code.
- dbt models built on events: use dbt-sql-model-review.
- Turning a PRD into testable stories: use prd-acceptance-criteria-verifiable.

## Procedure

1. Agree the convention with the user: lowercase snake_case `object_action` (see [references/convention.md](references/convention.md)).
2. Write `tracking-plan.yaml` from the template below (events at two-space indentation).
3. Read the code (`.ts .tsx .js .jsx .py .rb .go .ex .exs .java .kt .php`; skip `node_modules`, `_build`, `deps`, `vendor`, `.git`). Find every call of the form `track("name"...)` or `capture("name"...)` whose first argument is a string literal.
4. For each event name apply:
   - SK078-R01: the name is absent from the plan's `events` list. Report `file:line: SK078-R01 event X is not in the tracking plan`.
   - SK078-R02: the name does not match `^[a-z][a-z0-9]*(_[a-z0-9]+)+$` (two or more lowercase segments joined by underscores). Report `file:line: SK078-R02 event X does not follow the object_action convention`.
5. Fix out-of-plan events (add to plan or remove) and rename those that break the convention.
6. Bump the plan `version` and write a short report of what was fixed.

## Plan template

```
version: 1
convention: object_action
events:
  - name: sign_up
    owner: growth
    properties:
      - name: plan
        type: string
        required: true
```

## Checklist

- [ ] Plan has a `version` and a `convention`.
- [ ] Every event has an owner.
- [ ] Every event in code appears in the plan (R01).
- [ ] Every event name follows the convention (R02).
- [ ] Required properties are listed with a type.
- [ ] Plan version bumped after changes.

## Limits

Only literal event names are checked; dynamic names are listed for manual review.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
