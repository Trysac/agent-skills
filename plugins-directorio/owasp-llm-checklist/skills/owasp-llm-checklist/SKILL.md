---
name: owasp-llm-checklist
description: "Review LLM app code against the OWASP Top 10 for LLM Applications 2025: ten risky-pattern searches, ten review questions answered from the code, and a written report. Claude uses Grep and reading; nothing is executed. Use when asked for an LLM security or OWASP LLM review."
license: MIT
---

# OWASP LLM Top 10 (2025) checklist

Review the user's own code base for the ten risks of the OWASP Top 10 for LLM Applications 2025 (LLM01 Prompt Injection to LLM10 Unbounded Consumption). The review has two parts: ten code-pattern searches, and ten questions that you answer by reading the code. This skill is defensive and applies only to code the user owns or is authorised to review. Claude runs no bundled program and does not execute the reviewed code.

## Procedure

1. **Scope.** Confirm the root directory to review. If the user did not give one, use the project root. Do not read anything outside it.
2. **Search.** With Grep, apply the ten patterns P01 to P10 from [references/patterns.md](references/patterns.md) to `*.py`, `*.ts` and `*.js` files, skipping `.git`, `node_modules`, `.venv`, `dist`, `build` and symlinks. A line ending with `# owasp-llm: ignore P01` is a reviewed false positive; skip it.
3. **Triage.** Open each hit at its file and line. Mark it as confirmed, false positive or needs a human. The patterns and their usual false positives are in the patterns reference. A hit is a hint, never proof.
4. **Answer the ten questions.** For each risk, read the relevant code and answer `yes` (mitigated), `no` (not mitigated), `na` (not applicable) or `unknown` (no evidence found). Cite file and line. The questions and what to look for are in [references/questions.md](references/questions.md).
5. **Report.** Write the report with the layout in [references/report-template.md](references/report-template.md). Give each risk one status:
   - `failed`: the answer is `no`.
   - `evidence-found`: at least one confirmed finding.
   - `open`: the question is unanswered or `unknown`.
   - `answered`: answered `yes` or `na` with no confirmed findings.
6. **Offer fixes.** Suggest the fix from the hint of each confirmed finding. Change the user's code only if the user asks, and keep each change small.

## Pattern overview

| Rule | Risk | Flags |
|---|---|---|
| P01 | LLM05 | `eval(` / `exec(` on completion, response, output, reply or content |
| P02 | LLM05 | `subprocess.*(... shell=True ...)` |
| P03 | LLM01 | f-string with request, req, query or user_input on a prompt or messages line |
| P04 | LLM02 | literal key starting `sk-ant-`, `sk-` or `AIza` (20+ key characters) |
| P05 | LLM10 | `create(`, `generate_content(` or `complete(` call without `max_tokens`, `max_output_tokens` or `maxTokens` |
| P06 | LLM03 | `pickle.load`, `joblib.load` or `torch.load` without `weights_only=True` |
| P07 | LLM03 | `trust_remote_code=True` |
| P08 | LLM07 | `return` or `jsonify` of the system prompt |
| P09 | LLM06 | `auto_approve=True` or a `dangerous...` flag set to true |
| P10 | LLM08 | `allow_dangerous_deserialization=True` |

## Rules

- Findings are hints, not proof. A risk without findings is not shown to be safe; it still needs an answer.
- Never print a full secret. If P04 matches, show only the first four characters, tell the user to rotate the key and to load it from a secret manager.
- Do not run, import or evaluate the reviewed code.
- Do not send code or findings to any outside service.
- The pattern searches cover Python, TypeScript and JavaScript line patterns only. Say so in the report; other languages and data flows need a manual review.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
