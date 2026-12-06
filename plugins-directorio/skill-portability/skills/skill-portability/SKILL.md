---
name: skill-portability
description: "Convert and validate a skill across Claude Code, Codex and Cursor: paths, frontmatter fields and rule formats, with a compatibility matrix. Use when publishing one skill for several agents or fixing cross-platform layout."
---

# Skill portability

Validate and prepare an agent skill so it works across Claude Code, Codex and Cursor, without symlinks that break on Windows or tool-specific path leaks. Claude inspects the skill folder and converts by editing files.

## When to use

- Converting a skill from Claude Code to Codex or Cursor.
- Checking whether an existing skill folder works across other agents.
- Consulting the compatibility matrix across agents.
- Diagnosing symlinks that fail on Windows checkouts.

## When NOT to use

- Writing the skill content or its description: use skill-trigger-writer.
- Agents other than Claude Code, Codex and Cursor: the matrix does not cover them.
- Checking a third-party skill before installing it: use skill-supply-guard.
- Measuring whether the converted skill behaves the same on each agent: run skill-evals per platform.
- Repo-wide agent context files: use agents-md-by-stack.

## Procedure

1. Read the source `SKILL.md` and list the folder layout, including symlinks.
2. Check the target in [references/compatibility-matrix.md](references/compatibility-matrix.md): directory layout, supported and required frontmatter fields.
3. SK023-R03: any symlink anywhere under the skill folder is a finding. Replace it with a real file copy.
4. SK023-R02: any line of `SKILL.md` containing `~/.claude/`, `~/.codex/`, `~/.cursor/`, `.claude/skills/`, `.codex/skills/`, `.cursor/rules/`, `/Users/`, `/home/` or a Windows drive path is a finding. Use paths relative to the skill root.
5. SK023-R06: the folder name must equal the frontmatter `name`.
6. Convert for the target: copy the folder to the target layout, drop or add frontmatter fields as the matrix says (Cursor also needs `globs` and `alwaysApply` plus a `RULE.mdc`).
7. Re-check and report `file:line: RULE message`.

## Limits

The matrix was verified at one point in time; confirm against current agent documentation.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
