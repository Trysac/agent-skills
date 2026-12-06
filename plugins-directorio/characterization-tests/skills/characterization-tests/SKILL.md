---
name: characterization-tests
description: "Create characterization (golden master) tests for legacy Java code before refactoring: find seams, record current behavior, detect nondeterminism and verify behavior is unchanged. Use when untested legacy Java code is about to be refactored."
---

# Characterization tests

Create a reproducible golden master safety net before touching legacy Java classes that lack unit tests. Claude reads the code and golden files; it does not run tests.

## When to use

- "I am going to refactor this legacy class."
- "Add tests before changing behavior."
- "Golden master" or "approval tests."
- "I don't know what this method does."

## When NOT to use

- Code that already has meaningful tests: strengthen those with property-mutation-testing or ai-test-reviewer.
- Languages other than Java; for Go use go-test-craft.
- Specifying behaviour the code should have: these tests freeze what it does today, bugs included.
- Planning the refactor itself: use strangler-refactor-plan once behaviour is pinned.

## Procedure

1. Identify the target class and inspect its dependencies for hidden nondeterminism using [references/seams-checklist.md](references/seams-checklist.md).
2. Introduce minimal constructor or parameter seams (`Clock`, `Random`, `Supplier<UUID>`, functional interfaces) without changing observable production behaviour.
3. Record baseline outputs into `.approved.json` golden files, for example under `src/test/resources/golden/`.
4. Check every file in the golden folder by reading:
   - `.received`, `.received.json`, `.received.txt` or any `.received.*`: SK015-R06 unapproved artifact present.
   - Approved files (`.approved.json`, `.approved.txt`, `.approved`, `.golden`, `.golden.json`): empty or whitespace-only is SK015-R03.
   - SK015-R02 nondeterminism in an approved file: an ISO-8601 timestamp (`2025-01-01T00:00:00`), a UUID (8-4-4-4-12 hex), or a default `Object.hashCode` (`com.acme.Order@4f023edb`).
5. Report as `file:line: RULE message`; fix seams or normalise output until clean.
6. Refactor in small steps keeping the characterization tests green.

## Limits

Detects nondeterminism patterns in recorded files only; it cannot prove the recorded outputs cover all behaviours.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
