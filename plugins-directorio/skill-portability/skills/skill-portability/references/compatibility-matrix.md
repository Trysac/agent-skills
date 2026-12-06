# Target compatibility matrix (verified 2025-05-01)

| Target | Directory layout | Supported frontmatter | Required frontmatter | Windows symlinks |
|---|---|---|---|---|
| Claude Code | `.claude/skills/<name>/SKILL.md` | name, description, allowed-tools, model, version, license | name, description | Replace with file copies |
| Codex | `.codex/skills/<name>/SKILL.md` | name, description, version, license | name, description | Replace with file copies |
| Cursor | `.cursor/rules/<name>/SKILL.md` plus `RULE.mdc` | name, description, globs, alwaysApply, version, license | name, description, globs, alwaysApply | Replace with file copies |

## Portability checklist
- [ ] `SKILL.md` starts with `---` YAML frontmatter containing `name` and `description`.
- [ ] Folder name matches the `name` field (SK023-R06).
- [ ] No symlinks anywhere under the skill directory (SK023-R03).
- [ ] No tool-specific home paths, `/Users/`, `/home/` or drive paths in `SKILL.md` (SK023-R02).
