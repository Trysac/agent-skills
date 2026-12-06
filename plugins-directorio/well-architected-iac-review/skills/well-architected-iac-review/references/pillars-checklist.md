# Checklist by pillar

## Reliability
- R01: every database has multi-AZ, zone redundancy or a replica.
- R02: every database has a backup retention of at least one day.
- R07: every database, virtual machine and load balancer has an alarm or diagnostic setting.

## Security
- R03 unencrypted storage: buckets, disks, file systems and database storage are encrypted at rest.
- R04 public exposure: no `0.0.0.0/0`, `::/0` or source address prefix `*` on inbound rules; no public ACL (`public-read`), public network access enabled, `publicly_accessible = true`, or public blob access allowed. Outbound (egress) rules are fine.

## Cost
- R05: every billable resource has tags (labels on GCP) such as cost-center and environment.
- R06: non-production resources do not use 2xlarge or larger sizes.

## Detection details (SK082)
- Resources checked for R03: aws_s3_bucket, aws_ebs_volume, aws_efs_file_system, aws_db_instance, azurerm_storage_account, azurerm_managed_disk and the Bicep storage account and disk types. Encryption counts when the block has an `encrypted`, `storage_encrypted`, infrastructure encryption or disk encryption setting true, a KMS key, a server-side encryption configuration, a customer-managed key, a disk encryption set, or an `encryption` block. For an S3 bucket, a separate `aws_s3_bucket_server_side_encryption_configuration` that names the bucket also counts.
- Resources checked for R05: the R03 types plus Azure and Google database servers, aws_instance, aws_lb, VMs and Kubernetes clusters. A `tags` or `labels` attribute or block must exist.
- R04 report message: `public access is open: <matched text>`, at the line of the first match, once per resource, unless the matching rule is an outbound rule.
