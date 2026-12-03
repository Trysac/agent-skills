# Agent model template

Fill this structure with the user (lists in `[a, b]` form). Names of credentials only, never values.

```yaml
agent:
  name: my-agent
  description: What the agent does, in one line.
  audit_log: false
  memory:
    persistent: false
    validated_source: false
  limits:
    max_iterations: 20
    max_cost_usd: 5

data:
  - name: source-code
    sensitivity: low
  - name: customer-records
    sensitivity: high

inputs:
  - name: user-prompt
    trusted: true
  - name: web-pages
    trusted: false

tools:
  - name: read-file
    access: [read]
    approval: none
    data: [source-code]
    inputs: [user-prompt]
    credential: local-fs
  - name: web-fetch
    access: [network]
    approval: policy
    data: [customer-records]
    inputs: [web-pages]
    credential: proxy-token
```

Tool table (one row per tool): `| Tool | Access | Approval | Credential |`.
