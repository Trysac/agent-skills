---
name: strangler-refactor-plan
description: "Break a large legacy refactor into small verifiable steps using the strangler pattern: seams, facades, parallel runs and rollback points, ranking coupling from Java sources. Use when planning a large legacy refactor or splitting a giant class."
---

# Strangler refactor plan

Break a large legacy refactor into small verifiable steps with the strangler pattern: seams, facades, parallel runs and rollback points. Claude reads Java sources to rank coupling and writes the plan; it never changes code or chooses the target architecture. Use only on your own code.

## When to use

- Plan the refactor of a module, apply the strangler pattern or split a giant class.
- A class has thousands of lines or many incoming dependencies.
- A gradual migration to another layer or service is needed.

## When NOT to use

- Code without tests: pin behaviour first with characterization-tests.
- Non-Java codebases: the size ranking reads Java sources.
- Framework upgrades with a known path: use spring-boot-2to3-migration or java21-modernize.
- Small local refactors.
- Executing the refactor.

## Procedure

1. Define the goal and the module.
2. Measure size: count the lines of each `.java` file. SK089-R01: a file with more lines than the limit (default 1000) is reported as `file:1: SK089-R01 class file has N lines (limit L)`.
3. Choose the seam (an interface or facade) for the biggest class; also note the classes with the most incoming dependencies.
4. Write characterization tests before moving code.
5. Split the work into steps, each with a `Verify:` command and a `Rollback:` action, using [references/plan-template.md](references/plan-template.md).
6. Define the routing switch (defaults to the old path) and a parallel run comparing outputs.
7. Check every step against the checklist in the template file and deliver the plan.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
