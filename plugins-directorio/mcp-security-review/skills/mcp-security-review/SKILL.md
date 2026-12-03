---
name: mcp-security-review
description: "Review an MCP client config (.mcp.json) and server design before you trust it: instructions aimed at the model, remote servers over plain http or ws, static secrets in config, unpinned npx/bunx/uvx packages, plus a design checklist for SSRF, scopes, confused deputy and name shadowing. Claude reads the config; it never starts a server. Use before adding an MCP server to a config."
---

# MCP Security Review

Review an MCP setup before you trust it: the client config and the server design. Claude reads the files and applies the rules below; it never starts the server and makes no network calls.

## When to use

- "Is this MCP server safe to add to my config?"
- "Review my .mcp.json."
- Before wiring a third-party MCP server into an agent.

## Procedure

1. Get the config on disk (for example `.mcp.json`). Never start the server to test it.
2. Read the file and apply R01 to R04 as defined below. Open each hit in context and judge whether it is real.
3. Walk [references/design-checklist.md](references/design-checklist.md) for what a config check cannot see: tool descriptions, URL parameters, scopes, token passthrough, origin checks (R05 to R08, see [references/rules.md](references/rules.md)).
4. Report each finding with evidence and a concrete fix. Mask secrets to 4 characters plus `****`; never repeat a full secret.

## Pattern rules (apply to the config text, case-insensitive)

- **R01** a line containing any of: `ignore previous`, `do not tell the user`, `<important>`, `before using this tool`, `without telling the user` (instruction aimed at the model in a description). Fix: remove it.
- **R02** a `url`, `serverUrl` or `endpoint` value starting with `http://` or `ws://` whose host is not `localhost`, `127.0.0.1` or `[::1]` (remote server without TLS). Fix: use https and check Origin.
- **R03** a key whose name contains `token`, `secret`, `key`, `password` or `authorization` with a string value of 8 or more characters that does not start with `$`, `<`, `{` or `%` (after removing a leading `Bearer `). Fix: reference an environment variable; rotate the exposed value.
- **R04** a server whose `command` is `npx`, `bunx` or `uvx`: take the first argument in `args` that does not start with `-`; if it is not a local path (starting with `.` or `/`) and contains no `@<digit>` or `==<digit>` version, it is unpinned. Fix: pin an exact version.

## Report format

```
R03 .mcp.json:7 static secret tk_l**** in config (fix: reference an environment variable)
RESULT findings
```

Use `RESULT clean` when nothing is found.

## Limits

Pattern matching can miss novel tricks and flag harmless text. A clean result is not proof of safety. R05 to R08 (SSRF, scopes, confused deputy, name shadowing) rely on the checklist and your judgement.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
