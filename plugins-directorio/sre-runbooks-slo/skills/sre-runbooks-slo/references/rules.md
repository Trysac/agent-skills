# SLO rules, burn rates and runbook template

## Validation rules
- SK049-R01 `objective` must satisfy 0 < objective < 1.
- SK049-R02 `sli` needs both a non-empty `good` and `total` query.
- SK049-R03 `window` must be one of 7d, 14d, 28d, 30d, 90d (default 30d if absent).
- SK049-R08 `owner` missing or one of tbd, todo, none.
- SK049-R07 each runbook (Markdown) needs a heading for each of: symptom, impact, diagnosis, mitigation, escalation, verification (Spanish equivalents accepted: sintoma, impacto, diagnostico, mitigacion, escalamiento, verificacion). Report at line 1 of the runbook.

## Burn-rate tiers (30-day window, Google SRE Workbook)
| Tier | Long window | Short window | Burn factor | Budget consumed | Severity | Action |
|---|---|---|---|---|---|---|
| Fast page | 1h | 5m | 14.4 | 2% in 1 hour | critical | Page immediately |
| Slow page | 6h | 30m | 6.0 | 5% in 6 hours | critical | Page on-call |
| Ticket | 3d | 6h | 1.0 | 10% in 3 days | warning | Next-day ticket |

## Formula (show each step)
error_budget = 1 - objective; threshold = error_budget x burn_factor. An alert fires when the error ratio exceeds the threshold in both its long and short window.
Example, objective 0.999: budget 0.001. Fast page 0.001 x 14.4 = 0.0144 (1.44%). Slow page 0.001 x 6.0 = 0.006 (0.6%). Ticket 0.001 x 1.0 = 0.001 (0.1%).

## Rule skeleton
Recording rules store the error ratio per window (for example `slo:error_ratio:rate5m`, `rate30m`, `rate1h`, `rate6h`, `rate3d`), computed as 1 - (good / total) over that window. One alert per tier: `expr: slo:error_ratio:rate1h > THRESHOLD and slo:error_ratio:rate5m > THRESHOLD`, with `labels.severity` from the table, and `annotations.runbook_url` pointing at the runbook.

## Runbook template
```markdown
# Runbook: <AlertName>
- Service: <service>
- Owner: <team>
- SLO objective: <objective> over <window>
## Symptom
What the burn-rate alert measures and which user journeys fail.
## Impact
User impact and how fast the monthly error budget is consumed.
## Diagnosis
1. Check recent deployments or config changes.
2. Inspect the SLI good and total queries.
3. Check upstream dependencies and resource saturation.
## Mitigation
1. Roll back recent changes if correlated.
2. Enable degraded fallback or circuit breakers.
3. Scale capacity or shed non-critical load.
## Escalation
1. Page primary on-call for <team>.
2. Escalate to the incident commander after 15 minutes if unmitigated.
## Verification
1. Confirm the 5m and 30m burn rates drop below 1.0.
2. Confirm the alert resolves and capture notes for the blameless postmortem.
```
