---
name: secrets-precommit
description: "Review files for leaked secrets (cloud, GitHub, Slack, Stripe, Google, AI keys, private keys, high-entropy assignments) using ten written patterns, reporting only a redacted prefix, never the secret. Claude searches the files you point to. Use when the user asks to check staged files or a repo for secrets before committing."
---

# secrets-precommit

Detects ten kinds of secrets in text files and reports where they are without ever printing the full value (at most four leading characters plus `****`). Claude searches and reads the files you point to; no program is run and nothing is sent anywhere.

## When to use

- Before a commit or push: "check my staged files for secrets".
- Reviewing a repository or a diff for leaked keys, tokens or private keys.
- Defining team-specific secret patterns and allowlists to apply during a review.

It reviews the files you give it. It does not read git history and cannot validate whether a match is a live credential.

## Procedure

1. Choose the files. For staged changes, ask the user for the list (`git diff --cached --name-only --diff-filter=ACM`), or run that command only with the user's permission.
2. Search each file with the prefix-only expressions in [references/rules.md](references/rules.md), so the output contains only the first characters of a match. Skip symlinks, directories, binary files (NUL byte in the first 8 KiB), files over 1 MiB, and paths the user allowlisted.
3. For each hit, report `path:line:column: rule-id: <redacted>`. Open the file at that position only if needed to judge whether it is a real secret, and do not repeat the value.
4. If it is real: remove it from the code and load it at run time from the user's secret store; treat the value as exposed and tell the user to rotate it (anything that reached a shared remote or log is compromised).
5. If it is a placeholder or test value, suggest changing it so it no longer looks like a credential, or marking the line with the comment `secrets-precommit:allow` (a line containing it is ignored), or allowlisting the path.
6. After the user's fix, search again and report clean only when nothing remains.

Never copy a secret into your reply, a commit message or a report; quote the rule id, file and line only. Reading a file puts its text into Claude's context: for files likely to hold real secrets (`.env`, key files), prefer the prefix-only search over opening the file.

## Built-in rules

`aws-access-key-id`, `github-token`, `github-fine-grained-pat`, `slack-token`, `stripe-live-key`, `google-api-key`, `anthropic-api-key`, `openai-api-key`, `private-key-block`, `generic-assignment` (a quoted value of 12 or more characters without spaces assigned to a name containing key, secret, token, password, passwd or api_key, with Shannon entropy of at least 3.5 bits per byte). Token rules match only when the token is not touching another letter, digit or underscore. Patterns: [references/rules.md](references/rules.md).

## Limits

Secrets in history, encoded (base64, hex) or split across lines are not found; a match can be a false positive; anyone who can edit the allowlist or add the allow marker can suppress findings. Automatic checks on every commit are outside this skill.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
