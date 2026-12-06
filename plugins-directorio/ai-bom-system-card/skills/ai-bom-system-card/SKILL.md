---
name: ai-bom-system-card
description: "Inventory the models, datasets, providers and limits of an AI system from repo files and write an auditable AI-BOM and system card. Reads files only and never reads secrets. Use when listing the models and providers a project uses or drafting its system card."
---

# AI-BOM and system card

Inventory models, datasets and providers from repo files and write an auditable AI-BOM and system card. Claude reads files only and never reads environment variables, `.env` files or secrets, and never prints key values.

## When to use

- "Make the AI-BOM of this project."
- "Which models and providers do we use?"
- "Write the system card."

## When NOT to use

- Models or providers configured only through environment variables or a secrets store: list them by hand with the user.
- Software dependency inventories (SBOM) for non-AI packages: use an SBOM generator.
- Checking that listed packages exist: use hallucinated-dependency-check.
- Legal classification: use eu-ai-act-classification-dossier with the inventory as input.
- Measuring model quality: cite results from skill-evals; this skill does not evaluate models.

## Procedure

1. Search the files the user points at (skip `.git`, `node_modules`, `.env*` and `aibom.yaml`; read `.py .js .ts .json .md .yaml .yml .txt`) for model identifiers matching `gpt-<digit>...`, `claude-...`, `gemini-...`, `mistral-...` (case-insensitive).
2. SK056-R01: a model identifier is unversioned when it contains neither an 8-digit date (`20250101`), an ISO date (`2025-01-01`) nor a trailing `v<number>`. Report `file:line: SK056-R01 model X has no version`.
3. SK056-R03: every Python `load_dataset(` call is a dataset; report it as having no recorded license until the user supplies one.
4. Ask the user for what files do not reveal: licenses, versions, training data, provider data region, owner.
5. Build `aibom.yaml` from [references/system-card-template.md](references/system-card-template.md).
6. Check the card fields: `intended_use` and `limits` non-empty (SK056-R04), `bias_evaluation` non-empty (SK056-R05), `review_date` non-empty (SK056-R07). Report any empty one as `aibom.yaml:1: RULE missing key`.
7. Re-check until no finding remains, then save the card with a date and version.

## Output

Findings as `file:line: RULE message`, the component table (name, kind, version, provider, owner), the filled card, and a list of unknowns the user must fill.

## Limits

Name matching is a regex heuristic and misses models set through variables. No evaluation of model quality, no legal conclusion.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
