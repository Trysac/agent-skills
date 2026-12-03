# ai-test-reviewer

Review AI-generated tests for empty assertions, tautologies, tests that only verify mocks and fake coverage, using ten written rules. Claude reads the test files and applies the checklist. Use when auditing JUnit, Kotest, MockK, Mockito, Go or JS/TS tests before merging.

This plugin packages one Claude skill, `ai-test-reviewer`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written rules; there is no bundled program. Version 0.1.1, by José Miguel Gómez.

## What it does

- Finds tests with no assertion (R01) and assertions that compare a value with itself (R02).
- Finds skipped tests without a reason (R07).
- Checks the judgment rules: asserting a stub, mocked subject, swallowed failures, not-null-only checks, self-computed expectations, mock-heavy tests and vague names.
- Proposes a real assertion for each confirmed finding, and an approve, review or reject verdict.

## How to use

Install the plugin, then ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Review the tests the assistant just wrote in src/test."
- "Are these tests real or just coverage?"
- "Audit these Go tests before I merge."

You can also invoke it directly as `/ai-test-reviewer:ai-test-reviewer`. The step-by-step procedure Claude follows is in `skills/ai-test-reviewer/SKILL.md`, and the detailed rule tables are in the skill's `references/` folder.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a corrected file or a report to a path you choose).
- No hooks, no MCP servers and no background processes.

## Install

From the Claude plugin directory:

```
/plugin install ai-test-reviewer
```

A version of this plugin with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills

## License

License: MIT (see plugin.json). The full text is in the `LICENSE` file in this folder.
