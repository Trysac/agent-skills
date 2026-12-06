# Savings rules and formulas

| Id | Rule | Estimate |
|---|---|---|
| SK079-R04 idle | Not a storage type (storage, disk, volume, ebs, s3, bucket, blob), `cpu_avg_pct` below 2 and `network_mbps` empty or below 0.1. Confirm with the owner, then stop or delete. | 100% of the resource cost |
| SK079-R01 rightsizing | Average CPU at or below 20%. Check peaks and memory first. | 50% of the cost |
| SK079-R02 reservation | Production load running 160 or more hours a week without commitment. | 30% of the cost |
| SK079-R03 scheduled shutdown | Non-production running beyond 60 hours a week. | cost x (running_hours - 60) / running_hours |
| SK079-R05 storage | Not accessed for 90 days or mostly empty: archive or shrink. | state assumption |
| SK079-R06 ownership | Resource has no owner value. | none; governance fix |

Apply each resource to one saving only; pick the larger applicable one and do not stack them.

## Worked example

Resource daily cost 12.00, monthly = 12.00 x 30 = 360.00.
- Idle: saving = 360.00.
- Rightsizing (CPU 15%): 360.00 x 0.50 = 180.00.
- Reservation (production, 168 h/week): 360.00 x 0.30 = 108.00.
- Scheduled shutdown (dev running 168 h/week): 360.00 x (168 - 60) / 168 = 360.00 x 0.642857 = 231.43.

Finding line format: `inventory.csv:LINE: SK079-R04 idle resource ID`.
