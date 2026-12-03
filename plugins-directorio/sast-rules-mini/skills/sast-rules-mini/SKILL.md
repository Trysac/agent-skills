---
name: sast-rules-mini
description: "Review Python code for ten security issues: eval/exec, shell=True, pickle, unsafe yaml, weak hashes, disabled TLS, hardcoded secrets, SQL built from strings, mktemp, debug=True. Claude searches and reads the code with written rules; nothing is executed. Use when the user asks for a security scan or review of Python files."
---

# sast-rules-mini

Static security review for Python source against ten rules (PY001 to PY010) plus PY000 for files that cannot be read or parsed. Claude finds candidates with Grep, reads the surrounding code and decides whether each is a real risk. Import aliases matter (`import subprocess as sp` is still `subprocess`). Nothing is imported or executed.

## When to use

- The user asks for a security review, a SAST-style pass or a "quick scan" of Python files or a repository.
- Before merging Python changes that touch subprocess calls, deserialisation, SQL, TLS or credentials.

It covers Python only and does not follow data flow across functions or files. For other languages or deep taint analysis, say so instead of claiming coverage. It does not produce SARIF files by itself; if the user needs SARIF, say that the full marketplace version does.

## Procedure

1. List the `*.py` files in scope (Glob). Skip `.git`, `.venv`, `venv`, `node_modules` and symlinked directories. Files over about 1 MiB, non-UTF-8 files and files with syntax errors are reported as PY000 and not analysed.
2. For each rule, search with Grep for the candidate expressions below, then read the lines around each hit (and the file's `import` lines, to resolve aliases).
3. Decide per hit using [references/rules.md](references/rules.md) (exact detection conditions, vulnerable and safe examples).
4. A line carrying `# nosast: PY00X` (or `# nosast` for every rule) is a reviewed suppression: do not report that rule on that line, but mention suppressions you honored.
5. Report each finding as `path:line:column: [SEVERITY] RULE: message`, sorted by path, line, column, rule. Summarise by severity. A clean review prints `No findings detected.`
6. Fix real findings with the safe alternative in the reference only when the user asks; prefer changing code over suppressing. Re-review the changed lines afterwards.

## Rules at a glance

| Id | Severity | Detects | Grep for |
|---|---|---|---|
| PY000 | low | file could not be parsed, read or is too large | n/a |
| PY001 | high | `eval` / `exec` called by bare name | `\b(eval\|exec)\(` |
| PY002 | high | `shell=True` in subprocess calls, `os.system`, `os.popen` | `shell\s*=\s*True`, `os\.(system\|popen)` |
| PY003 | high | `pickle`, `marshal`, `shelve` loading | `(pickle\|marshal)\.loads?\(`, `shelve\.open` |
| PY004 | high | `yaml.load` without `SafeLoader` / `CSafeLoader` passed as `Loader=` | `yaml\.load\(` |
| PY005 | medium | MD5 / SHA-1 unless `usedforsecurity=False` | `hashlib\.(md5\|sha1)`, `hashlib\.new\(` |
| PY006 | high | `verify=False` in `requests` calls, `ssl._create_unverified_context` | `verify\s*=\s*False`, `_create_unverified_context` |
| PY007 | medium | non-empty string assigned to a name matching password, passwd, secret, token or api_key | `(password\|passwd\|secret\|token\|api_key)\w*\s*[:=]` |
| PY008 | high | SQL built with f-string, `.format`, `%` or `+` passed to `execute` / `executemany` | `\.execute(many)?\(` |
| PY009 | medium | `tempfile.mktemp` | `mktemp\(` |
| PY010 | medium | `.run(debug=True)` | `debug\s*=\s*True` |

(Inside Markdown table cells `\|` stands for a plain `|` alternation.)

## Reporting

Summarise by severity, list each finding with file and line, state what was fixed and what was suppressed and why, and note the scope limits. Never paste a secret value into the report: PY007 findings name the variable, not its content.

## Limits

No inter-procedural data flow, no cross-file tracking, no analysis of code built at run time (`getattr`, `__import__` and reflection can hide a dangerous call). A clean review means none of these ten patterns were found; it is not proof that the code is secure.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
