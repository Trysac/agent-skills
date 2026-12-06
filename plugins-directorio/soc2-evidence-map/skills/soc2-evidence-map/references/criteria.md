# Criteria and evidence rules

Not legal advice. Criteria data last verified 2026-12-03.

| Rule | Criterion | Category | Evidence that counts | Where to look | Gap message | Owner |
|---|---|---|---|---|---|---|
| SK052-R01 | CC8.1 | Security | Branch protection declared with required approving reviews above 0 (`required_approving_review_count` 1 or more, or `require_code_owner_reviews` true) | `.tf`, `.yml`, `.yaml`, `.json` files | No mandatory pull request review is declared (CC8.1) | Engineering lead |
| SK052-R02 | CC7.1 | Security | A dependency scanner step in CI: dependency-review-action, npm/yarn/cargo audit, pip-audit, osv-scanner, trivy, snyk, govulncheck, bundler-audit, dependency-check | CI workflow folders and `.gitlab-ci.yml` | No dependency scanning runs in CI (CC7.1) | Engineering lead |
| SK052-R03 | CC6.1 | Security | A file named like access-control, access-policy or access-management (hyphen or underscore) | any file name | No access policy is documented (CC6.1) | Security lead |
| SK052-R04 | C1.1 | Confidentiality | IaC with `encrypted = true`, a non-empty `kms_key_id`, `kms_master_key_id`, `sse_algorithm` or `server_side_encryption_configuration` | `.tf`, `.yml`, `.yaml` | No encryption is declared in IaC (C1.1) | Infrastructure lead |
| SK052-R05 | CC7.4 | Security | A file named like incident-response or incident-plan | any file name | No incident response plan is documented (CC7.4) | Security lead |
| SK052-R06 | A1.3 | Availability | A file named like restore-test, restore-drill, backup-restore or dr-test | any file name | No restore test is recorded (A1.3) | Infrastructure lead |

Not evidence: a CODEOWNERS file alone, a dependency update bot alone, `encrypted = false`, or a commented line.

Output: one line per gap, `.:0: SK052-Rnn message`, then the reminder "Not legal advice. Criteria data last verified 2026-12-03."
