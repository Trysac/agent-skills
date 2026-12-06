---
name: backup-dr-restore-runbook
description: "Write and validate backup and disaster recovery runbooks from an inventory: RPO and RTO per system, restore steps, test cadence, and gaps between backup frequency and RPO. Use when writing a DR plan or checking backups against RPO and RTO."
---

# Backup and DR restore runbook

Write and validate backup and disaster recovery runbooks from an inventory file. Claude reads files only; it never runs a backup or a restore.

## When to use

- "Write a disaster recovery plan."
- "Check our backups against RPO and RTO."
- "Prepare the backup section for an audit or insurance questionnaire."

## When NOT to use

- Running a restore test: your team runs drills; this skill writes and validates runbooks.
- Service SLOs and alerting: use sre-runbooks-slo.
- Finding missing backups in Terraform or Bicep: use well-architected-iac-review.
- Systems not in an inventory file: list them first.
- Database migration rollback: use zero-downtime-migrations or deploy-plan-rollback.

## Procedure

1. Collect an inventory in YAML, one entry per system: `name`, `data_domain`, `backup_domain`, `rpo_hours`, `rto_hours`, `backup_frequency_hours`, `owner`, `escalation_contact`, `last_restore_test`, `restore_steps` (a list).
2. Check every system against the table in [references/rules.md](references/rules.md) (SK081-R01 to R06). Report `file:line: RULE system: message`.
3. Write one runbook per system from the template in `references/rules.md`.
4. Define the test calendar: next test due = last test + maximum age (90 days by default).
5. Write the report for the auditor: open gaps with a date to close each.

## Limits

Reads declared values only; it cannot verify that backups actually restore.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
