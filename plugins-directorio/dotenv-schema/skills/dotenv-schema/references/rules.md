# .env parsing rules

- Skip blank lines and lines that start with `#`.
- An `export ` prefix is accepted. Keys must match `^[A-Za-z_][A-Za-z0-9_]*$` and the line must contain `=`; otherwise report a syntax error at that line (reason only).
- Unquoted values are trimmed and cut at the first ` #` (space then hash).
- Single-quoted values are literal.
- Double-quoted values support `\n`, `\t`, `\"` and `\\` and cannot span lines.
- There is no variable expansion.
- Limits: 1 MiB per file, 10,000 lines, 65,536 bytes per value; beyond that, stop and say so.

## Value checks

- `int`: optional sign and decimal digits that fit in 64 bits; then `min` and `max` apply (E003 if outside).
- `bool`: exactly `true`, `false`, `1` or `0`.
- `url`: has a scheme and a host, no spaces or control characters.
- `duration`: Go syntax such as `30s`, `1h30m`, `250ms`, `1.5s`, or `0`; units `ns`, `us` (or `µs`), `ms`, `s`, `m`, `h`.
- `enum`: exactly one of `values`, case-sensitive.
- `string`: `minLength` and `maxLength` count bytes (E003); `pattern` is searched in the value (E004).

A required variable with a `default` does not trigger E001.
