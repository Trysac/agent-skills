---
name: agent-threat-model
description: "Build a threat model for an AI agent from a short description of what it can touch: blast radius per tool, STRIDE reading adapted to agents, seven starter checks, ranked threats with mitigations, as a Markdown report. Claude does the scoring by hand from written tables. Use for agent design reviews and security sections. Use for agent design reviews and security sections."
---

# Agent threat model

Build a threat model for an AI agent from a description of what it can touch. Claude fills a model, scores each tool with a table, walks STRIDE, ranks threats and writes a Markdown report. It works from what the user tells it; it never runs the agent and never touches the user's systems.

## When to use

- "Threat model my coding agent."
- "What is the blast radius of this agent's tools?"
- "Which tool should require human approval first?"
- "Write the security section for our agent design doc."

## Procedure

1. **Collect the model.** Ask for, or draft with the user, the structure in [references/model-template.md](references/model-template.md): the data the agent can reach (sensitivity low, medium or high), the inputs (trusted true or false), the agent settings (audit log, persistent memory and whether its source is validated, iteration and cost limits) and every tool with access (read, write, network, execute), approval (none, policy, human), data, inputs and credential.
2. **List the tools** in a table: tool, access, approval, credential.
3. **Score each tool** with the blast radius table in [references/blast-radius.md](references/blast-radius.md).
4. **Walk STRIDE** per tool and per boundary with [references/stride-agent.md](references/stride-agent.md); write down only threats the agent can really be put in.
5. **Run the seven checks** in [references/checks.md](references/checks.md) (SK004-R01 to R07) as a starting list. A control already in place goes under assumptions, not threats.
6. **Rank** by likelihood times impact (see checks.md): 9 critical, 6 to 8 high, 3 to 5 medium, below 3 low.
7. **Write the report** from [references/report-template.md](references/report-template.md): for every threat one mitigation and the residual control that remains.

## Scoring recap

Blast radius = sum of access values (read 1, write 2, network 2, execute 3; add one for each access the tool has) + highest data sensitivity it can reach (low 0, medium 1, high 2; only if it lists data) + approval (none 2, policy 1, human 0). Total 8 or more critical, 6 to 7 high, 4 to 5 medium, 0 to 3 low.

## Output

A Markdown report with: summary, trust boundaries, a blast radius table, ranked threats with a STRIDE letter each, mitigations with residual control, and a list of assumptions. Show the report; write a file only if asked.

## Rules of the road

- State assumptions. A threat model is only as good as the description it starts from.
- Treat anything a third party can write (web pages, issues, emails, files from others) as untrusted input.
- Never paste real secrets into the model. Names of credentials are enough.
- A human approval gate counts only when a person reads each action. An automated policy is not a human gate.

## Limits

Manual scoring from the tables; results depend on the accuracy of the description. Worked models and a mitigation catalog are not included.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
