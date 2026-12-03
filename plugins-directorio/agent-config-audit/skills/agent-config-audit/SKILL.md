---
name: agent-config-audit
description: "Audit Claude Code settings files (.claude/settings*.json) for broad allow rules, arbitrary interpreters, network tools without a domain, missing deny rules and secrets in approved commands, then propose a minimal patch. Claude reads the file and applies five written rules. Use before sharing a repo or after a leak."
---

# Agent config audit

Review the permission configuration of a coding agent and propose the smallest patch that closes the risk. Claude reads Claude Code settings files and applies rules SK001-R01 to R05. It never runs the commands it reads and runs no program.

## When to use

- "Review my settings.json for Claude Code" or "are my permissions too broad?"
- "I pasted a token into an approved command, what now?"
- "Harden the permissions of this repo before I share it."

Use it only on configuration you own.

## Procedure

1. Locate the config files: project (`.claude/settings.json`), local (`.claude/settings.local.json`) and user level. Ask the user for the path of the user-level file; do not guess it.
2. Read each file. If it is not valid JSON (for example unbalanced braces), say so and stop for that file.
3. Apply the five rules in [references/rules.md](references/rules.md). The detection tables there (interpreter list, network command list, secret token patterns and minimum lengths) are exact; use them as written.
4. Group findings by risk: execution (R01, R02), exfiltration (R03), secret exposure (R04, R05).
5. Propose a minimal patch as a diff. Replace each broad rule with the narrowest command the user actually needs. Do not apply it.
6. Ask the user to confirm each change one at a time.
7. If R05 fired, a secret is exposed: follow [references/rotation-plan.md](references/rotation-plan.md) before anything else. Revoke first, tidy up after.
8. After the user edits the file, read it again and confirm no critical or high findings remain.

## Rules covered

| Id | Severity | What |
|---|---|---|
| SK001-R01 | high | unscoped allow (`Bash`, `Bash(*)`, `*`) |
| SK001-R02 | high | arbitrary interpreter allowed (`python -c`, `bash`, `sh`) |
| SK001-R03 | high / medium | network tool or `WebFetch` allowed without a domain |
| SK001-R04 | medium | no deny rule for env files, `~/.ssh`, `~/.aws`, `*.pem` |
| SK001-R05 | critical | secret inside the file (value always masked in the report) |

## Report format

One finding per line: `id | severity | line | evidence`, for example `SK001-R01 | high | 4 | Bash(*)`. Mask every secret to its first four characters followed by `****`; never reproduce a full secret in the answer. End with `RESULT findings` or `RESULT clean`.

Then give: a short table of findings, a diff proposal per finding marked as a proposal, and for R05 the rotation steps in order.

## Limits

- Claude Code settings files only. Codex and Cursor configs are not covered by these rules.
- Does not scan version control history or cloud provider configuration.
- A clean result means these five rules passed, not that the setup is safe.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
