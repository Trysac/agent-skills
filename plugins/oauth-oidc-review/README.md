# oauth-oidc-review

Review OAuth2/OIDC implementations in code and config: PKCE, state/nonce, JWT validation, redirect URI matching, token storage and scopes. Provider-neutral; works on files only.

This plugin packages one Claude Code skill, `oauth-oidc-review`, with its reference notes and bundled helper scripts. It is a "lite" edition: it performs the checks described below and in the skill's `references/` folder. Version 0.1.0, by José Miguel Gómez.

## What it does

- Review OAuth2/OIDC implementations in code and config: PKCE, state/nonce, JWT validation, redirect URI matching, token storage and scopes.
- Provider-neutral; works on files only.

## How to use

Install the plugin, then ask Claude in plain language; the skill loads when the request matches its description. Example prompts:

- "Review my OAuth2 login code for PKCE, state and nonce."
- "Is my JWT validation complete?"
- "Check redirect URI matching and token storage."

You can also invoke it directly as `/oauth-oidc-review:oauth-oidc-review`. The step-by-step workflow Claude follows is in `skills/oauth-oidc-review/SKILL.md`.

## Scope and limits

- Configuring an identity provider tenant (Entra, Okta, Keycloak): the skill reviews your code and config, not the provider console.
- Webhook signature verification: use webhook-payment-idempotency-review.

## What it runs and accesses

This plugin bundles the following scripts. Nothing else is executed by the skill.

- `skills/oauth-oidc-review/scripts/scan-lite.sh` - Lite POSIX scanner for SK041-R03, SK041-R05, and SK041-R06.

**Language and dependencies.** The shell scripts are POSIX `sh` and use `awk` and, depending on the script, standard Unix tools such as `sort`, `find`, `grep`, `sed` or `mktemp`; there is nothing to install. They do not run `git`, compilers or any program found in the files they read.

**Files read.** Only the files or directories you pass as arguments. The scripts do not search outside those paths.

**Files written.** None. The scripts only print results to standard output and standard error and never modify the files they read.

**Network and environment.** No network access (the scripts contain no network calls) and no environment variable reads.

**Execution of scanned content.** Files you point the skill at are parsed as text and never imported or executed.

This plugin adds no hooks, MCP servers or background processes.

## Install

```
/plugin marketplace add Trysac/agent-skills
/plugin install oauth-oidc-review@trysac-skills
```

Source repository: https://github.com/Trysac/agent-skills

## License

MIT. The full text is in the `LICENSE` file in this folder.
