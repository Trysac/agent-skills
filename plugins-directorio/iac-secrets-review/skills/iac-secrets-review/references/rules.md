# IaC secrets rules and checklist

Sensitive key names (case-insensitive substring): password, passwd, pwd, secret, token, api_key, apikey, access_key, private_key, client_secret, auth_token, db_pass.

A value counts as a literal when it is a non-empty quoted string that does not start with `${`, `REPLACE_` or `<REPLACE_`.

| Rule | Target | Description | Safe alternative |
|---|---|---|---|
| SK050-R01 | Terraform `.tf` | A `variable` block whose name is sensitive and whose `default` is a literal | Remove `default`, set `sensitive = true`, pass at runtime |
| SK050-R02 | Terraform `.tf` | A sensitive attribute (other than `default`) assigned a literal in a resource or module | Reference `var.<name>` or a Vault data source |
| SK050-R03 | Helm `values.yaml` and other YAML (not a Secret manifest, no `sops:` block, not a secretGenerator) | A sensitive key with a literal value; ignore keys named like existingSecret, secretName, secretKey, secretRef and values that are empty, null, `~`, `{{...}}` or placeholders | `existingSecret` or SOPS |
| SK050-R04 | Kustomize | A `secretGenerator` with inline `literals` entries `NAME=value` | `ExternalSecret` or a SOPS generator |
| SK050-R05 | Terraform `.tfvars` | A versioned `.tfvars` with a sensitive key set to a literal | Encrypt with SOPS or inject via the CI secret store |
| SK050-R06 | All IaC files | An inline PEM private key (`-----BEGIN ... PRIVATE KEY-----`, including RSA, EC, DSA, OPENSSH, ENCRYPTED) | Vault or a cloud secret manager |
| SK050-R07 | Kubernetes | A committed `kind: Secret` manifest with `data` or `stringData` entries (no `sops:` block) | `ExternalSecret` or SOPS |
| SK050-R08 | `.tfstate` | A versioned Terraform state file that is not empty (`"resources": []` is fine) | Remote encrypted backend and a gitignored `.tfstate` |

## Post-migration checklist

- [ ] No finding remains on the repository.
- [ ] No literal secrets in `.tf`, `.tfvars`, `values.yaml` or `kustomization.yaml`.
- [ ] Previously exposed credentials rotated in the upstream provider.
- [ ] Git history cleaned if the secret was pushed to a shared remote.
