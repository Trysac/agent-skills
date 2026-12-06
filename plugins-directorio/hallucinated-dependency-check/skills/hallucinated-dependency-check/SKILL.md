---
name: hallucinated-dependency-check
description: "Check dependency manifests and flag package names that look hallucinated or suspicious before installing, using written heuristics only. Use when an agent added dependencies or a package name looks unfamiliar."
---

# Hallucinated dependency check

Offline review of dependency manifests before `install`. Claude reads manifests with written heuristics and makes no network calls and installs nothing. Findings are hints, never proof. Use on your own code only.

## When to use

- "An agent added or changed dependencies."
- "This package name looks plausible but unfamiliar."
- "Check the manifests right before I run an install."

## When NOT to use

- Calls to functions that do not exist in a real package: use api-hallucination-check.
- Known vulnerabilities: use a vulnerability scanner.
- Confirming a package is legitimate: verify the registry page and maintainer yourself.
- License and maintenance health of Go modules: use go-deps-review.
- Maven, Gradle or NuGet health beyond names: use jvm-dotnet-deps-review.

## Procedure

1. Find the manifests: `package.json`, `requirements*.txt`, `Cargo.toml` (skip `node_modules`).
2. Extract dependency names with their line numbers:
   - package.json: keys inside `dependencies`, `devDependencies`, `optionalDependencies`, `peerDependencies` (one dependency per line).
   - requirements: each non-comment line; the name ends at the first of space, `=`, `<`, `>`, `!`, `~`, `;`, `[`, `@`; skip lines starting with `-`.
   - Cargo.toml: keys under `[dependencies]`, `[dev-dependencies]`, `[build-dependencies]`.
3. SK095-R01: a name that is not in the small known list (react, lodash, express, requests, numpy, flask, django, serde, tokio, axios) and contains a filler pattern: `-utils-helper`, `-helper-utils`, `-pro-ai`, `-ai-pro`, `-ultimate-ai`, `-super-utils`. Report `file:line: SK095-R01 name has the filler pattern X`.
4. SK095-R03: for package.json and Cargo.toml, a dependency with no entry in the lockfile next to it (`package-lock.json` containing `"node_modules/<name>"`, or `Cargo.lock` containing `name = "<name>"`). Requirements files are exempt.
5. Walk [references/checklist.md](references/checklist.md) for manual checks (one letter away from a popular package, git or URL sources).
6. Ask the human to confirm every flagged name; do not install anything. Suggest the closest well-known package.
7. Deliver a short report.

## Limits

Short known list and two rules only; names outside the list are not automatically suspicious. Suggest searching the registry yourself and checking the publisher.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
