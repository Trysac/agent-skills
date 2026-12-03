---
name: agent-sandbox-policy
description: "Design and review a sandbox policy.yaml for a coding agent: classify risk (read-only analysis or workspace edits), start from a baseline template, restrict paths, commands and network, and check the file against three written rules. Claude validates the policy by reading it. Use when someone asks what sandbox an agent needs."
---

# Agent Sandbox Policy

Use this skill when the user asks:
- "What sandbox do I need for this agent?"
- "Design the policy for paths, commands, and network"
- "Validate my policy.yaml"
- "I want to run the agent unsupervised, what limits should I set?"

Covers Tiers 1 and 2 and rules SK010-R01 to R03. Claude drafts and reviews the policy by reading and reasoning; no validator program is run.

## Procedure

1. **Classify the risk tier (1 or 2).** Use the questionnaire in [references/risk-questionnaire-lite.md](references/risk-questionnaire-lite.md): Tier 1 is read-only analysis, Tier 2 is workspace code modification.
2. **Draft `policy.yaml` from a template.** Copy the Tier 1 or Tier 2 baseline from [references/templates-lite.md](references/templates-lite.md).
3. **Customize paths and commands** with the user, keeping the explicit credential denies (`~/.ssh`, `~/.aws`, `./.env`).
4. **Validate the file by reading it** with the checklist below.
5. **Recommend the isolation boundary.** Tier 1: OS user permissions with a read-only workspace mount. Tier 2: rootless devcontainer with a workspace-only volume mount.
6. **Document accepted exceptions:** any user-approved path or binary addition.
7. **Re-validate after every edit** until no finding remains. Write the file only if the user asks.

## Validation checklist

Policy shape: top-level keys only `tier` (value 1 to 4), `paths`, `commands`, `network`, `limits`; sections use `allow:` / `deny:` lists of `- item`. Problems with the file itself are reported as `ERROR` with the line: tab indentation, a malformed line, an unknown top-level key, an invalid tier value, a missing `tier`. Stop and fix those first.

Then apply, ignoring `#` comments and surrounding quotes on items:

| Rule | Where | Finding |
|---|---|---|
| SK010-R01 | each item under `paths.allow` | the item is `/`, `/*`, `~`, `~/`, starts with `~/`, or is `/home`, `/root`, `/Users` (root or home directory allowed) |
| SK010-R02 | `paths.deny` as a whole | not all three are present: `~/.ssh` (or `~/.ssh/`), `~/.aws` (or `~/.aws/`), `./.env` (or `.env`); reported once, at the `paths:` line |
| SK010-R03 | each item under `commands.allow` | the item does not start with `/`, or contains `..` (commands must be absolute paths such as `/usr/bin/git`) |

## Report format

`file:line: RULE message`, for example `policy.yaml:7: SK010-R03 allowed command git must use an absolute path`. End with `RESULT findings` or `RESULT clean`, then the recommended isolation boundary.

## Limits

This version covers Tiers 1 and 2 and these three rules; it does not check network domains, limits values or tiers 3 and 4. A clean result means these rules passed, not that the sandbox is sufficient.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
