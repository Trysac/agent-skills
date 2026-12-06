# aims.yaml template and clause structure

Not legal advice. Verified 2026-12-03. Summaries are original wording; read the standard itself for requirements.

```yaml
organization: Example Co
scope:
  boundaries: What is in and out of scope
  context: Why the system exists
interested_parties:
  - Customers
ai_systems:
  - name: Example model
policy:
  management_commitment: Top management commits to the policy.
risk_assessment:
  method: Yearly workshop
review:
  plan: Quarterly management review
  next_date: 2027-03-01
```

Key to rule: `scope.boundaries` R01, `policy.management_commitment` R02, `ai_systems` R03, `risk_assessment` R04, `review.plan` R06.

## Clause structure

| Clause | Topic | Typical evidence |
|---|---|---|
| 4 | Context: issues, interested parties, scope, the management system | context note, parties list, scope statement |
| 5 | Leadership: commitment, AI policy, roles | signed policy, role assignments |
| 6 | Planning: risks and opportunities, risk assessment and treatment, impact assessment, objectives, changes | risk register, treatment plan, objectives |
| 7 | Support: resources, competence, awareness, communication, documented information | training records, document index |
| 8 | Operation: planning and control, risk assessment, treatment and impact assessment in operation | runbooks, assessment records |
| 9 | Performance: monitoring, internal audit, management review | metrics, audit reports, review minutes |
| 10 | Improvement: continual improvement, nonconformity and corrective action | action log |

For every row: name an owner, link the evidence, and mark the row a gap when nothing exists.
