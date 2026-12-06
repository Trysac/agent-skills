---
name: pii-in-logs-review
description: "Review C# logging code for personal data and secrets leaking into logs: interpolated values, whole-object logging, headers and exceptions. Reports file, line and rule only, never the value. Use when auditing C# logging for personal data or secrets."
---

# PII in logs review

Review C# logging code for personal data and secrets leaking into logs: interpolated values, whole-object logging, headers and exceptions. Claude reports file, line and rule only and never copies the matched value. Defensive use on your own code.

## When to use

- "Check whether we log personal data" or "log audit."
- Privacy audit preparation.
- Code such as `_logger.LogInformation($"...{user}")`, Serilog `{@Request}`, logging of `Authorization`, request bodies or exceptions with data.

## When NOT to use

- Logging code in languages other than C#.
- Secrets in infrastructure files: use iac-secrets-review.
- A full privacy assessment: use dpia-privacy-by-design.
- Already shipped logs: purge stored data with your logging platform.
- Personal data in LLM traces: use genai-otel-instrumentation.

## Procedure

1. Find the logging framework (ILogger, Serilog, NLog).
2. Read `.cs` files (skip `bin`, `obj`). Find log calls: an expression like `logger.LogInformation(`, `_log.Debug(`, `Log.Error(` (an identifier containing `log`, then `.`, then trace, debug, information, info, warn, error, critical, fatal, verbose or log, then `(`). A call continues over following lines until a semicolon (up to 10 lines).
3. Before judging a call, drop comments and string literal text, but keep `{placeholders}` and interpolated expressions; ignore any name containing mask, redact, sanitize, scrub or hash followed by parentheses, and names containing `cancellation`.
4. Apply (case-insensitive), reporting `file:line: RULE message` without any value:
   - SK094-R01: the call mentions email, dni, phone, mobile, ssn, passport, iban, password, passwd, secret or token.
   - SK094-R03: the call mentions authorization or cookie.
5. Review each finding by variable and property name; never copy the value into the report.
6. Propose masking, exclusion lists or a log DTO, and tests that fail if the leak returns.
7. Deliver the report using [references/checklist.md](references/checklist.md).

## Limits

Heuristic and call-based; custom wrappers with unusual names are missed.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
