---
name: agent-docs-compressor
description: "Compress SKILL.md, AGENTS.md and CLAUDE.md without losing instructions: find repeated lines and oversized sections, move rare detail into references/ with progressive disclosure, and verify the result against an instruction inventory and a diff. Claude does this by reading the file. Use when context files are long."
---

# Agent Docs Compressor

Shrink a context file without losing a single instruction. Claude measures and reads the file itself; no program is run.

## When to use

- "Compress my CLAUDE.md without losing rules."
- "My SKILL.md is too long, move parts to references/."
- "Remove redundancy from AGENTS.md."

## Procedure

1. Measure: read the file, note its size in bytes (or characters) and estimate tokens as bytes divided by 4 (rounded up).
2. Detect (see [references/rules.md](references/rules.md)):
   - R01 repeated lines: normalize each line outside code fences (lowercase, strip list markers `-`, `*`, `+`, `1.`, replace runs of non-alphanumerics by one space, trim). Ignore lines with fewer than 3 words. Report a line whose normalized text equals an earlier one, citing the first line number.
   - R03 oversized sections: count the lines under each heading (excluding the heading, counting lines in code fences too is not needed; fence markers are not counted). Report sections with more than 40 lines.
3. Write the instruction inventory by hand: number every imperative sentence (see [references/checklist.md](references/checklist.md)).
4. Rewrite: merge duplicates, shorten wording, move rarely needed detail to `references/<topic>.md` and link it from the main file. Keep code and commands byte for byte.
5. Check the inventory: every number must still be present, inline or in a linked reference. Also check R02 to R06 from the rules table.
6. Show the user a unified diff (original against rewrite) and the token saving.
7. Apply only after approval, and keep the original as `<file>.orig`.

## Report format

```
R01 CLAUDE.md:42 duplicate of line 7: Always run tests before commit. (fix: keep one copy)
R03 CLAUDE.md:60 section "Release notes" has 58 lines (fix: move it to references/ and link it)
tokens (approx, bytes/4): 1840
RESULT findings
```

Use `RESULT clean` when R01 and R03 find nothing.

## Limits

Reading-based detection. Near duplicates (R02), filler (R04), changed code (R05) and lost instructions (R06) depend on Claude's judgment and the inventory; a clean result does not mean the file is minimal. Never apply a rewrite without approval.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
