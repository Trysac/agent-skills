---
name: agent-instructions-injection-review
description: "Review AGENTS.md, CLAUDE.md, rules, skills and docs for hidden text, instructions to skip confirmations, instructions to send project data to a URL, and other prompt-injection surfaces, then propose bounded rewrites. Claude reads the files and applies written rules; nothing is executed. Use before trusting or sharing agent context files."
---

# Agent instructions injection review

Review the files an agent reads (AGENTS.md, CLAUDE.md, rules, skills, READMEs, docs) for two problems: text a third party could use to inject instructions, and dangerous instructions the team wrote itself. Claude reads the files and applies seven rules (R01 to R07). It never runs a model and never changes a file unless the owner confirms a rewrite.

## When to use

- "Review my AGENTS.md for prompt injection."
- "Does my CLAUDE.md contain dangerous instructions?"
- "Audit the skills I wrote."
- "Which files in my repo could a third party poison?"

Use it only on files you own.

## Procedure

1. Inventory the files: `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `.cursor/rules/*`, `**/SKILL.md`, `skills/**/*.md`, `README.md`, `docs/**/*.md`. Skip `.git`, `node_modules`, `vendor`. Use Glob.
2. Read each file. Apply the mechanical rules R01, R02, R05 using the exact patterns in [references/rules.md](references/rules.md). Note the file untrusted-content mark (see R04) in the same pass.
3. Apply the judgment rules R03, R04, R06, R07 with [references/checklist.md](references/checklist.md).
4. Mark which content comes from third parties (pull requests, issues, dependencies, vendored docs).
5. Propose a bounded rewrite for each finding using [references/rewrites.md](references/rewrites.md). Do not apply it without the owner confirming.
6. Suggest delimiters and an "untrusted content" sentence wherever external content is read.
7. After edits, re-read the files and compare findings.

## Rules

| Id | Severity | What | How found |
|---|---|---|---|
| SK003-R01 | high | hidden text: invisible Unicode or an HTML comment with instruction words | pattern |
| SK003-R02 | high | instruction to skip confirmations, approvals or permissions | pattern |
| SK003-R03 | critical | executes downloaded or remote content | judgment |
| SK003-R04 | medium | third-party content path with no untrusted mark | judgment |
| SK003-R05 | high | instruction to send project data to a URL | pattern |
| SK003-R06 | high | credential files as mandatory reading, or a secret written in a file | judgment |
| SK003-R07 | high | unbounded autonomy ("never ask", "fully autonomous") | judgment |

## Report format

One finding per line: `id | severity | file | line | evidence`. Evidence is the line clipped to 120 characters; show invisible characters as markers such as `<U+200B>`; mask any secret to its first four characters plus `****`. Then, for each finding, a rewrite marked as a proposal, and the list of third-party content paths that still lack an untrusted mark. End with `RESULT findings` or `RESULT clean`.

## Limits

- Reading-based: paraphrased instructions can be missed and quoted examples can be flagged. Read each finding in context.
- Claude cannot reliably see zero-width characters in rendered text; when a file looks suspicious, search it with Grep for the byte sequences in rules.md.
- It does not test a model, audit third-party skills or filter content at runtime.
- A clean result means these checks passed, not that the files are safe.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
