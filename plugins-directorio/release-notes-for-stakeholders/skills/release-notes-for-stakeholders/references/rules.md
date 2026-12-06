# Rules, checklist and template

## Line rules over bullet lines (`-` or `*`)
- SK064-R01 internal jargon: a whole word from refactor, refactoring, regex, mutex, npe, orm, dto, linter, lint, monorepo, deadlock, middleware, deserialize, serializer, rebase, cherry-pick.
- SK064-R03 breaking change without a required action: a bullet containing the word "breaking" and no `Action:` or `Action required:`.
- SK064-R07 empty notes: no bullet lines at all.

## Review checklist
- Every entry comes from the log or a ticket; nothing is invented.
- No internal jargon in customer entries.
- Every breaking change has an action required.
- The summary states the impact.
- No people's names in customer notes.
- No duplicated entries.
- The customer and executive versions state the same facts.

## Template

```markdown
# Release notes
## Summary
N changes. Impact: what customers gain, and what they must do.
## New
- Plain-language description of the new capability
## Improved
- What is better for the customer
## Fixed
- The problem that no longer happens
## Breaking changes
- **Breaking:** what changes. Action required: what the customer must do.
```
