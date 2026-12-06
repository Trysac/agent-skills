# PR risk rules and rollback

| Rule | Factor | Detection | Base level | Rollback strategy |
|---|---|---|---|---|
| SK014-R01 | Destructive SQL migration | In `.sql` files or paths containing `migrations/` or `migrate/`, an added line with `DROP TABLE/COLUMN/INDEX/SCHEMA/CONSTRAINT`, `ALTER ... TYPE`, or `NOT NULL` without `DEFAULT` | Critical | Expand/contract or inverse SQL migration |
| SK014-R02 | Infrastructure or configuration | A changed `.tf`, `.tfvars`, `.hcl`, a `Dockerfile*`, or a `.yaml`/`.yml` file that is not openapi or swagger | Medium | Restore prior config or state and redeploy |
| SK014-R03 | Authentication, RBAC or JWT paths | A path segment named auth, rbac or jwt (not a test file) | High | Disable the feature toggle or revert the release |
| SK014-R04 | Public API contract | An added line in an openapi, swagger or `.proto` file containing `required:`, `tenant_id` or `rpc ` | High | Pin the API version and redeploy the previous build |
| SK014-R05 | Major version upgrade in a dependency manifest or lockfile | Judgement | Medium | Restore the lockfile and rebuild the artifact |
| SK014-R06 | CI workflow or pipeline change | `.github/workflows/`, `.gitlab-ci.yml`, `Jenkinsfile` | Medium | Revert the workflow file on the default branch |
| SK014-R07 | Large diff | More than 800 changed (added plus removed) lines | Medium | Split the PR or prepare a full merge-commit revert |
| SK014-R08 | Production source changed without tests | A changed `.go .py .ts .tsx .js .jsx .rs .java .rb .cs` file and no test file (`_test.go`, `.test.`, `.spec.`, `tests/`) in the diff | Medium | Add regression tests before merging |
| SK014-R09 | High-risk change without a runtime feature flag | Any R01, R03 or R04 hit and no added line mentioning feature_flag, featureflag, isenabled, is_enabled or ff_ | High | Add a kill-switch flag before deployment |

## Pre-merge rollback checklist
- [ ] Can the change be disabled via a runtime feature flag in under 5 minutes?
- [ ] Are schema changes backward-compatible with the currently running application version?
- [ ] Is the exact revert command (`git revert -m 1 <sha>`) documented with an assigned owner?
- [ ] Are post-rollback verification metrics (error rate, p95 latency, auth success rate) defined?
