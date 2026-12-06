---
name: ai-usage-policy-provenance
description: "Draft a team AI usage policy and a provenance convention for AI-generated code (commit trailers, PR labels, review rules), and check a repo against it. Use when writing a team AI usage policy or deciding how to trace AI-generated code."
---

# AI usage policy and provenance

Draft a team AI usage policy and a provenance convention for AI-generated code, then check a repo against it. Not legal advice; regulation last verified 2026-12-03 (re-check before each delivery). The result is an internal team policy, not a certification, and a human must review it.

## When to use

- "Write the team AI usage policy."
- "How do we trace AI-generated code?"
- "What data must not go to an assistant?"
- "Define a review rule for PRs that used AI."

## When NOT to use

- Detecting AI-generated code without trailers or labels: the check reads declared provenance only.
- Security permissions of the coding agent: use agent-config-audit.
- AI management system evidence for an auditor: use iso42001-evidence-pack.
- Reviewing generated tests: use ai-test-reviewer.
- Wiring enforcement into CI: a separate change.

## Procedure

1. Ask which AI tools the team uses, which data classes exist and the risk level.
2. Write `docs/ai-policy.md` from [references/policy-template.md](references/policy-template.md).
3. Review the four sections: permitted uses, prohibited data, human review, traceability.
4. Check the repo against rules SK058-R01 to R07 ([references/rules.md](references/rules.md)) by reading the files. Report `file:1: RULE message` per failure.
5. Add the PR template field and the commit trailer convention (`AI-Assisted-By: <tool>`, label `ai-assisted`).
6. Record exceptions and the policy owner.
7. Save the policy with a version and a review date (YYYY-MM-DD).

## Limits

Keyword heuristic; it cannot judge quality, does not detect AI-generated code and gives no legal or IP advice.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
