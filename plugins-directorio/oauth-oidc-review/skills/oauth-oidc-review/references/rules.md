# OAuth2 and OIDC rules

## Pattern rules (line by line)
- SK041-R03: JWT signature verification disabled or `alg: none` accepted. Patterns: `alg` set to `none` (any quoting, `:` or `=`), `verify_signature` set to false, `ParseUnverified`.
- SK041-R05: `redirect_uri` wildcard or prefix comparison. Patterns: `redirect_uri` or `redirectUri` on a line with `*`; `redirect_uri` on a line with `startsWith` or `HasPrefix`.
- SK041-R06: token stored in web storage or logs. Pattern: `localStorage`, `sessionStorage` or `console.log` on a line that also contains `access_token`, `id_token` or `refresh_token`.

## Checklist

1. Authorization Code with PKCE
- [ ] SK041-R01: `code_challenge` and `code_challenge_method=S256` sent on `/authorize`; `code_verifier` sent on `/token`.
- [ ] SK041-R02: unpredictable `state` and OIDC `nonce` bound to the user session and verified on callback.
- [ ] SK041-R05: `redirect_uri` matched by exact equality, no wildcards or prefix checks.
- [ ] SK041-R07: legacy implicit flow (`response_type=token`) and `grant_type=password` disabled.

2. JWT and ID token validation
- [ ] SK041-R03: signature verified against a trusted JWKS or public key; `alg: none` rejected; an asymmetric algorithm allowlist pinned (RS256, ES256).
- [ ] SK041-R04: `iss`, `aud` and `exp` claims validated on every token.

3. Token storage and client hygiene
- [ ] SK041-R06: `access_token`, `id_token` and `refresh_token` never written to `localStorage`, `sessionStorage`, URL query strings or logs.
- [ ] SK041-R08: least-privilege scopes requested; `client_secret` loaded from a secret manager, not hardcoded.
