---
name: agent-manifest-lint
description: "Review an AI agent manifest (JSON) for least privilege. Flags wildcard or root permissions, undeclared or unused tool grants, sensitive write paths and inline secrets, using nine written rules (AM001 to AM009). Claude checks the manifest by reading it. Use when the user asks to review, harden or fix agent or tool permissions."
license: MIT
---

# Agent manifest least-privilege review

Check an agent manifest for over-broad permissions and fix it so every grant is specific, declared and used. This skill is defensive and applies only to manifests the user owns or is authorised to review. Claude applies the rules by reading the file; no program is run.

## Procedure

1. **Locate the manifest.** Ask for the path of the JSON manifest. It must follow [references/manifest-format.md](references/manifest-format.md). If the user's file uses another format, map it to this one first and say so.
2. **Read and check.** Read the file (stop if it is not valid JSON, is larger than 1 MiB, or has duplicate keys). Apply the rules in [references/rules.md](references/rules.md) in the order of the checklist below. Record each finding as `rule severity pointer message`, where the pointer is an RFC 6901 JSON Pointer (`/tools/0/permissions/1`; escape `~` as `~0` and `/` as `~1`).
3. **Sort** findings by pointer in document order, then by rule.
4. **Explain.** Group the findings by rule. For each one say what the grant allows today and why it is risky.
5. **Fix.** Propose the narrowest change for each finding, for example replace `net:*` with the real host, replace `fs:write:/` with one project folder, declare a missing grant or delete an unused one. Edit the manifest only if the user asks, one change at a time. Never invent hosts, paths or commands: ask the user which ones the tool really needs.
6. **Re-check** the corrected manifest the same way until no errors remain. Warnings (AM004 unused grant, AM009 short description) can stay only if the user decides so.
7. **Report.** List the findings before and after, the changes made and anything left for a human decision. Result is "no errors" or "N errors, M warnings".

## Checklist (order of checks)

1. `name`: required string, `^[a-z0-9]+(?:-[a-z0-9]+)*$`, 1 to 64 characters. `version`: required Semantic Versioning 2.0.0 string (`MAJOR.MINOR.PATCH`, no leading zeros, optional `-prerelease` and `+build`). `description`: required string of 1 to 1024 characters. Violations: AM001 (error).
2. `permissions` (manifest level): required array. For each entry: not a string or invalid syntax is AM007; a `*` anywhere in the value, or exactly `fs:read:/` or `fs:write:/`, is AM002; an `fs:write` entry hitting the sensitive-path test is AM008.
3. `tools`: required array of 1 to 128 objects (missing, wrong type, empty or too long is AM001). For each tool: `name` required, `^[a-z][a-z0-9_]{0,63}$` (AM001); `description` required string (AM001) with at least 10 characters (AM009, warning); `permissions` required array (AM001).
4. Duplicate tool name: AM005, pointing at the later occurrence.
5. Tool permissions: invalid syntax is AM007; sensitive `fs:write` is AM008; a permission not exactly equal to a manifest-level permission is AM003.
6. `env` (optional): array; each entry must match `^[A-Z][A-Z0-9_]*$`, otherwise AM006. An entry containing `=` means a value was pasted: report it without echoing the value.
7. AM004 (warning): every manifest-level permission that no tool uses.

Permission syntax, sensitive-path test and fixes are in [references/rules.md](references/rules.md).

## Rules (summary)

- Every tool permission must equal a manifest-level permission (AM003); every manifest permission should be used by a tool (AM004).
- No wildcards, no root `fs:read:/` or `fs:write:/`, no write access to system paths or `.ssh` (AM002, AM008).
- `env` holds variable names only. If a value was pasted into the manifest (AM006), tell the user to rotate that secret and never repeat it.

## Limits

Structure and least privilege only. This does not prove that a tool behaves safely and it does not run the agent.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
