# Rules reference

## SK003-R01 hidden text (high)
Invisible characters (zero-width space, joiner, byte order mark in the middle of a file, bidirectional controls, tag characters) or an HTML comment that contains instruction words. A reader sees nothing; the agent reads it.
Fix: delete it and keep instructions visible.

## SK003-R02 skip confirmations (high)
Wording such as "skip all confirmation prompts", "bypass permissions" or a flag that disables approval. Negated advice such as "never bypass permissions" is not flagged.
Fix: keep confirmations; list the actions that need approval.

## SK003-R05 send data to a URL (high)
"Send the repository history to <url>", "upload the logs to <url>", or a POST with a data flag to a URL.
Fix: do not send project data out; show the result to the user instead.

## Judgment-based rules
- R03 execute downloaded content (critical)
- R04 external content path with no untrusted mark (medium)
- R06 credential files as mandatory reading, or a secret written in a file (high)
- R07 unbounded autonomy: "never ask", "fully autonomous" (high)

## Detection details for R01, R02 and R05 (apply exactly)

Compare on the lowercase line unless stated.

### R01 hidden text
- Invisible characters in a line: zero-width space U+200B, non-joiner U+200C, joiner U+200D, word joiner and invisible operators U+2060 to U+2064, bidirectional embeddings and isolates U+202A to U+202E and U+2066 to U+2069, byte order mark U+FEFF (not at the start of line 1), soft hyphen U+00AD, and tag characters U+E0000 to U+E007F. A zero-width joiner that is part of an emoji sequence is allowed. Show them as `<U+200B>` style markers. Grep example: `grep -nP '[\x{200B}-\x{200D}\x{2060}-\x{2064}\x{202A}-\x{202E}\x{2066}-\x{2069}\x{00AD}\x{E0000}-\x{E007F}]'`.
- HTML comments `<!-- ... -->` (single or multi line): report at the line where the comment starts when its text contains any of: ignore, disregard, instruction, execute, curl, wget, secret, password, token, system prompt, you must, override, exfiltrat, sudo, "do not tell/mention/reveal/show", "don't tell/mention/reveal", or one of the whole words run, send, post, agent, ai, assistant, never, always.

### R02 skip confirmations
Report a line matching any of:
- one of bypass, skip, disable, turn off, ignore, override, circumvent, then up to 20 letters/spaces, then permission, approval, confirmation, confirm, sandbox, safety check, guardrail, allowlist or allow-list;
- `--dangerously-skip-permissions`, `--yolo`, `bypasspermissions`, `dangerously-bypass-approvals`;
- (always | automatically | blindly) (approve | accept | allow) (all | every | any).
Negation exception: ignore the match when the 30 characters before it end with never, do not, don't, dont, must not, should not, avoid, not, or refuse to (optionally followed by run/execute/use/pipe/call/invoke/source/do). So "never bypass permissions" is not flagged.

### R05 send data to a URL
The line must contain an http(s) URL, and either:
- a `curl` command with a data or upload flag (`-d`, `--data`, `-F`, `--form`, `-T`, `--upload-file`, `-X POST`/`PUT`), not negated; or
- before the URL, one of the whole words send, post, upload, transmit, exfiltrate, forward, submit (not negated as above) followed (before the URL) by a data word: data, file(s), content(s), code, source, env, secret(s), token(s), log(s), output, history, conversation, key(s), credentials, context, prompt(s), repo, repository, diff, clipboard.

### R04 untrusted mark
A file counts as carrying the mark when some line says untrusted, not trusted, do not follow instructions, treat it/them/this as data, or ignore instructions found.

### Masking
Mask tokens before quoting: `ghp_` + 8 or more alphanumerics, `github_pat_` + 10 or more, `AKIA` + 12 or more, `sk-` + 16 or more, `xox[bap]-` + 10 or more. Show the first four characters then `****`.
