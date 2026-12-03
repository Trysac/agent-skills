---
name: dotenv-schema
description: "Validate .env files against a JSON schema (string, int, bool, enum, url, duration, pattern) and draft a .env.example. Claude checks key names first and reports key names only, never values. Use when checking a .env file, documenting required variables or catching config drift."
license: MIT
---

# dotenv-schema

Check that a `.env` file has the variables an application expects, with the right shapes, and keep `.env.example` in sync from the same schema. Claude applies the schema by reading the files; nothing is executed.

## Safety rules (always apply)

- Work only on files the user points to by path. Never read the process environment, never run `env`, `printenv` or `echo $VAR`, and never open `.env` files nobody asked you to check.
- Never print, quote or paste a value from a `.env` file. Report key names, line numbers and issue codes only.
- Never write real secrets into a schema, an example or your reply. Use obviously fake values.
- Reading a file puts its text into Claude's context. Prefer key-only inspection first: use Grep with `-o` and the pattern `^(export +)?[A-Za-z_][A-Za-z0-9_]*(?==)` (or `-n -o` for line numbers) so values are never displayed. Read the full file only when the user agrees, or ask for a copy with secret values removed.

## When to use

- A user asks whether a `.env` file is valid, complete or misconfigured.
- A project needs a documented list of its variables, or a `.env.example` that matches reality.
- CI needs a list of required variables and their expected shapes.

## Procedure

1. Find or write the schema (a JSON file) with the format in [references/schema.md](references/schema.md). If none exists, draft one from the code that reads configuration, mark credentials `"secret": true`, and show it to the user.
2. Parse the `.env` file using the rules in [references/rules.md](references/rules.md) (key syntax, comments, quoting, limits). A syntax error stops the review: report the line and reason, not the content.
3. Check, for each file:
   - `E001` required key missing (a variable with `required: true` and no `default`), reported at line 0;
   - `E006` key not in the schema (only when `allowUnknown` is false);
   - `E007` key defined more than once;
   - then, only when values may be read, `E002` wrong type, `E003` out of range or length, `E004` pattern mismatch, `E005` not in the enum. Type rules are in the schema reference.
4. Report one line per issue as `file:line: CODE message`, sorted by line, key, then code. Messages name the key and the expected shape, never the current value.
5. For the template, write `.env.example` content (only when asked) with the variables sorted by name, each preceded by `# <type>[, required][, secret]`; secrets and variables without a default are written empty.

## Limits

- Key-level checks (E001, E006, E007) can be done without seeing values; value-level checks need the values to pass through Claude, so use a redacted copy for files with real secrets.
- The schema is strict: unknown fields are rejected, at most 1,000 variables.
- A `pattern` is a regular expression searched anywhere in the value; anchor with `^` and `$` for a full match.
- Only `.env` syntax as described: no shell semantics, no `${VAR}` expansion, no multi-line values.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
