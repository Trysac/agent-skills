---
name: a2a-agent-card
description: "Review and draft A2A protocol Agent Cards (v1.0.0 field rules): required fields, JSON-path issues, media type and URL rules, and the well-known discovery URL. Claude checks the file by reading it. Use when the user writes, reviews or debugs an agent-card.json."
---

# a2a-agent-card

Check an A2A Agent Card against the v1.0.0 field rules, draft a card from a short description, and
work out the well-known discovery URL. Claude does all of this by reading the file and applying the
rules below; nothing is executed and nothing is fetched from the network.

## When to use

- The user writes or edits an `agent-card.json` and wants it checked.
- The user wants a new Agent Card drafted from a description of their agent.
- The user asks where an agent card must be published for discovery.

## Procedure: review a card

1. Read the card file (stop and tell the user if it is larger than about 1 MiB or is not valid JSON).
2. Walk the fields in the order of [references/rules.md](references/rules.md), applying every rule.
   Record each problem as `severity path code`, for example `error skills[0].tags missing`.
   Use JSON paths with array indexes (`supportedInterfaces[0].url`).
3. Sort the findings by path, then by code. Print `ok` when there are none.
4. Explain each finding in one sentence with the fix. Do not silence warnings
   (`unknown_field`, `unknown_binding`) without telling the user what they mean.
5. If errors exist, offer the corrected JSON. Write a file only if the user asks.
6. Never put secrets (tokens, keys) in a card; it is meant to be public. Flag any that you see.

## Procedure: draft a card

1. Collect: name, description, version, at least one interface (url, protocolBinding,
   protocolVersion) and at least one skill (id, name, description, tags). Ask for anything missing.
2. Use the layout in [references/card-spec.md](references/card-spec.md). Defaults: input and output
   modes `["text/plain"]`; the interface list is stored under `supportedInterfaces`.
3. Review the result with the procedure above before showing it. Present keys sorted, 2-space indent.

## Procedure: discovery URL

For a base URL with scheme `http` or `https` and a host, the card lives at
`<scheme>://<host>[:port]/.well-known/agent-card.json`. Drop any path, query and fragment from the
base URL and lower-case the host. A URL without those parts is invalid (`invalid_url`).

## Severity summary

Errors: `missing`, `type`, `empty`, `invalid_url`, `invalid_media_type`, `duplicate_skill_id`.
Warnings: `unknown_field`, `unknown_binding`. Errors mean the card is invalid; warnings alone do not.

## Limits

- Field rules only: Claude does not contact the agent, verify signatures or test endpoints.
- Rules follow A2A v1.0.0; other protocol versions may differ.
- The contents of `securitySchemes`, `securityRequirements` and `signatures` are checked only for
  being an object or a list.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
