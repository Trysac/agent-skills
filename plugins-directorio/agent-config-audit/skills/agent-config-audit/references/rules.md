# Rules reference

## SK001-R01 unscoped allow (high)
`"Bash"`, `"Bash(*)"` or `"*"` in `permissions.allow` lets every shell command run without approval.
Fix: list the exact commands, for example `Bash(git status:*)`, `Bash(npm test:*)`.

## SK001-R02 arbitrary interpreter (high)
`Bash(python -c:*)`, `Bash(bash:*)`, `Bash(sh -c:*)`, `Bash(node -e:*)`, `Bash(eval:*)` accept any code as argument, so they bypass every other rule.
Fix: allow a specific script, such as `Bash(python scripts/check.py)`.
Not flagged: `Bash(python -m pytest:*)` (a fixed module) and any interpreter with a script path.

## SK001-R03 network without domain (high, medium for WebFetch)
`Bash(curl:*)`, `Bash(wget:*)`, `Bash(nc:*)` and a bare `WebFetch` can send files or tokens to any host.
Fix: pin the host, for example `Bash(curl https://api.example.com/:*)` or `WebFetch(domain:example.com)`.

## SK001-R04 missing deny rules (medium)
No deny entry mentions `.env`, `.ssh`, `.aws` or `.pem`, so the agent may read credentials.
Fix: add to `permissions.deny`: `Read(./.env*)`, `Read(~/.ssh/**)`, `Read(~/.aws/**)`, `Read(**/*.pem)`.

## SK001-R05 secret in an approved command (critical)
A token or key appears in a rule or value (GitHub tokens, AWS access keys, `sk-` keys, Slack tokens, bearer headers, `password=` style values, private key headers).
The output shows only the first four characters followed by `****`.
Fix: revoke and rotate first (see `rotation-plan.md`), then remove the value and read it from the tool's own secret storage.

## Detection details (apply these exactly when reading)

Entries come from the string arrays under `"allow"`, `"deny"` and `"ask"` (usually inside `permissions`). Only `allow` entries are classified for R01 to R03; `deny` entries feed R04.

Parse an entry as `Tool(spec)`; without parentheses the whole string is the tool and there is no spec.

- R01 (high): tool is `*`, or tool is `Bash` and the spec is absent, empty or one of `*`, `**`, `:*`, `*:*`.
- R03 (medium): tool is `WebFetch` with no spec or spec `*` / `**`.
- For other tools only `Bash` is examined further. Strip a trailing `:*` or ` *` from the spec; the first word is the command (drop any path prefix, lowercase), the second word is its first argument.
- R02 (high): the command is one of: bash sh zsh dash ksh fish python python2 python3 node deno bun perl ruby php lua powershell pwsh cmd eval exec xargs env sudo; and the first argument is empty or one of `-c`, `-e`, `-ec`, `-lc`, `-command` (any case), `/c`. An interpreter followed by a script path or `-m module` is not flagged.
- R03 (high): the command is one of: curl wget nc ncat netcat telnet ssh scp ftp socat; and the rest of the spec contains neither `://` nor something that looks like a hostname (letters/digits/hyphens, a dot, then letters).
- R04 (medium): after reading all deny entries, report once if none of them contains the text `.env`, `.ssh`, `.aws` or `.pem`; list which are missing (`.env`, `.ssh`, `.aws`, `*.pem`). Anchor the finding on the line of `"permissions"` (line 1 if absent).
- R05 (critical): scan every line of the file (not only permissions) for these tokens, and report a hit only if the matched token meets the minimum length:

| Pattern | Minimum length |
|---|---|
| `gh[pousr]_` followed by letters/digits | 20 |
| `github_pat_` followed by letters/digits/underscore | 30 |
| `AKIA` followed by uppercase letters/digits | 20 |
| `sk-` followed by letters/digits/`_`/`-` | 23 |
| `xox[baprs]-` followed by letters/digits/`-` | 15 |
| `AIza` followed by letters/digits/`_`/`-` | 34 |

Also treat bearer headers, `password=` / `token=` style values and private key headers (`-----BEGIN ... PRIVATE KEY-----`) as R05 when you see them. Always mask: show only the first four characters plus `****`.
