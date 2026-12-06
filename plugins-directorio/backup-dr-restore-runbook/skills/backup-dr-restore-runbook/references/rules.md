# Rules and runbook template

| Id | Check |
|---|---|
| SK081-R01 | `backup_frequency_hours` is not greater than `rpo_hours`. Worked: RPO 4 h with a 24 h backup frequency means up to 24 h of loss, so the gap is 24 - 4 = 20 h. |
| SK081-R02 | A `last_restore_test` is recorded. |
| SK081-R03 | The last restore test is not older than the limit (90 days by default). |
| SK081-R04 | `backup_domain` differs from `data_domain` (another region or account). |
| SK081-R05 | Both `owner` and `escalation_contact` are present. |
| SK081-R06 | Every system with an `rto_hours` has at least one numbered restore step. |
| manual | Measured restore time of the last test is not above the RTO. |

Checklist: owner and contact, frequency within RPO, separate failure domain, restore test recorded and recent, RTO backed by steps, open gaps listed with a closing date.

## Runbook template (one per system)

```
## <system name>
### Objectives
- RPO: <hours>
- RTO: <hours>
### Ownership
- Owner: <team>
- Escalation contact: <on-call rota>
### Backup
- Data failure domain: <region or account>
- Backup failure domain: <a different region or account>
- Backup frequency: <hours, not above the RPO>
### Restore steps
1. <provision the target>
2. <restore the latest backup>
3. <verify the data>
4. <switch traffic and announce>
### Test schedule
- Last restore test: <date>
- Maximum age: <days>
- Next test due: <date>
- Record each test with date, tester, result and measured restore time.
### Gaps
- <findings still open>
```
