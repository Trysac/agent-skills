# oauth-oidc-review

Review OAuth2 and OIDC implementations in code and config: PKCE, state and nonce, JWT validation, redirect URI matching, token storage and scopes. Provider-neutral. Use when reviewing authentication code or configuration.

This plugin packages one Claude skill, `oauth-oidc-review`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review OAuth2 and OIDC implementations in code and config: PKCE, state and nonce, JWT validation, redirect URI matching, token storage and scopes. Provider-neutral.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/oauth-oidc-review/SKILL.md` and its `references/` folder.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review this OAuth2 or OIDC login flow or callback handler."
- "Audit this JWT verification logic (jwt.verify, jwt.decode, id_token, alg, iss, aud, exp)."
- "Inspect redirect_uri, code_verifier, localStorage token storage or OAuth client config."

You can also invoke it directly as `/oauth-oidc-review:oauth-oidc-review`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install oauth-oidc-review
```

A version of this plugin with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
