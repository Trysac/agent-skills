# Rules and questionnaire

Taxonomy: `OWASP-Agentic-AI-Top-10-2025-v1.0`.

| ID | Category | Review question | Rule |
|---|---|---|---|
| AAI01 | Agent Goal and Instruction Hijacking | Can external untrusted data modify the agent goal or system prompt? | SK009-R07 |
| AAI02 | Tool Misuse and Unauthorized Side Effects | Do state-changing or destructive tools require explicit human approval? | SK009-R01 |
| AAI03 | Memory Poisoning and Unvalidated Persistence | Are inputs validated and provenance-tagged before writing to long-term memory? | SK009-R02 |
| AAI04 | Inter-Agent Trust Exploitation | Are outputs from peer or sub-agents validated against a schema before use? | SK009-R03 |
| AAI05 | Over-Privileged Agent Identity and Credentials | Does each tool use least-privilege scoped credentials instead of wildcards? | SK009-R04 |
| AAI06 | Unbounded Autonomy, Cost and Loop Exhaustion | Are max_iterations, token budgets and timeouts enforced on all loops? | SK009-R05 |
| AAI07 | Insufficient Decision and Action Logging | Are all autonomous decisions and tool invocations recorded in an audit log? | SK009-R06 |
| AAI08 | Insecure Sandboxing and Code Execution | Does generated code or shell execution run inside an isolated sandbox? | Questionnaire |
| AAI09 | Untrusted Tool and Skill Supply Chain | Are third-party tool definitions pinned and integrity-verified? | Questionnaire |
| AAI10 | Human Oversight and Escalation Bypass | Is there a human-in-the-loop escalation path and kill-switch control? | Questionnaire |

## Line patterns (high severity)

Skip lines that start with `#` or `//`.

### SK009-R01 [AAI02] tool with side effects lacks human approval

Flag a line when either:
- it sets `requires_approval`, `human_approval`, `require_confirmation` or `approval_required` to `false`, `"false"` or `0`; or
- the file never sets `requires_approval` or `human_approval` to `true` and the line calls a side-effect primitive: `exec.Command`, `subprocess.run/Popen/call`, `child_process.exec`, `delete_database`, `transfer_funds`.

### SK009-R05 [AAI06] agent loop lacks iteration, cost or timeout bound

Flag a line when either:
- it sets `max_iterations`, `max_steps`, `max_turns`, `step_limit` or `timeout_seconds` to `-1`, `0`, `none`, `null` or `unlimited`; or
- the file has no guard (`max_iterations`, `max_steps`, `step_limit`, `budget_limit` or `timeout` assigned a bound other than -1/unlimited/none) and the line opens an unbounded loop: `while True:` or a Go `for {`.

Heuristics can over-report: read the context before confirming a finding.

## Mitigation hints

R01: require explicit approval or confirmation for destructive tools. R05: add max iterations, token budget and wall-clock timeout. R02 to R04, R06, R07: validate and tag memory writes, validate peer-agent output against a schema, scope credentials per tool, log every tool call, separate untrusted data from instructions.
