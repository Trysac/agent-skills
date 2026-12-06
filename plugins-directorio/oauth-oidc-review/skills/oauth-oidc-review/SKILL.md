---
name: oauth-oidc-review
description: "Review OAuth2 and OIDC implementations in code and config: PKCE, state and nonce, JWT validation, redirect URI matching, token storage and scopes. Provider-neutral. Use when reviewing authentication code or configuration."
---

# OAuth and OIDC review

Review OAuth2 and OpenID Connect implementations in code and configuration: PKCE, state and nonce, JWT validation, redirect URI matching, token storage and scopes. Provider-neutral and file-only: Claude sends no requests.

## When to use

- "Review this OAuth2 or OIDC login flow or callback handler."
- "Audit this JWT verification logic (jwt.verify, jwt.decode, id_token, alg, iss, aud, exp)."
- "Inspect redirect_uri, code_verifier, localStorage token storage or OAuth client config."

## When NOT to use

- Configuring an identity provider tenant: this reviews your code and config, not the console.
- Webhook signature verification: use webhook-payment-idempotency-review.
- Tenant isolation in authorization decisions: use multitenant-saas-isolation-review.
- Secrets in infrastructure files: use iac-secrets-review.
- Penetration testing a live login flow.

## Procedure

1. Identify the role (OAuth2 client, resource server API or authorization provider) and the active grant flow (Authorization Code with PKCE, Client Credentials and so on).
2. Scan files line by line for the pattern rules (SK041-R03, R05, R06) in [references/rules.md](references/rules.md).
3. Walk the full checklist (R01 to R08) against each step of the authentication lifecycle.
4. Inspect JWT validation line by line: signature enforcement, pinned algorithms, `iss`, `aud` and `exp` checks.
5. Audit token storage and logging.
6. Propose minimal code and configuration fixes.
7. Deliver a severity report ordered by file and line: `file:line: RULE message`.

## Limits

Static review; a clean scan is not a security guarantee.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
