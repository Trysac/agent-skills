# Design doc rules

## Heading classification (case-insensitive, first match wins)

| Section kind | Heading contains |
|---|---|
| open questions | "open question", "unresolved", "questions" |
| success criteria | "success", "metric", "acceptance", "criteria", "measur" |
| risks | "risk", "drawback", "concern", "threat" |
| alternatives | "alternative", "option(s)", "considered" |
| migration or rollback | "migrat", "rollout", "roll-out", "transition", "upgrade", "cutover", "rollback", "revert", "back out" |
| problem | "problem", "motivation", "background", "context", "goal", "objective", "overview", "summary" |

A deeper heading under an alternatives heading counts as one alternative.

## Rules

| Id | Check |
|---|---|
| SK062-R01 | A problem section exists and states the problem and who is affected. |
| SK062-R02 | At least two alternatives, counted as sub-headings under the alternatives section or, if none, bullet items in it. Doing nothing counts. |
| SK062-R03 | Each rejected alternative has a reason that can be challenged (manual). |
| SK062-R04 | A risks section exists with mitigations. |
| SK062-R05 | A migration section exists (heading with migrat, rollout, transition, upgrade or cutover) and a rollback plan exists (the words rollback, roll back, revert or back out appear anywhere). |
| SK062-R06 | A success criteria section exists and every bullet or numbered item in it contains a digit (a number and a window). Report each bullet without a digit. |
| SK062-R07 | Every bullet in the open questions section has an owner: an `@handle`, or `owner`, `dri` or `assignee` followed by `:`, `=` or `-` and a value. Items such as "none", "n/a" or "no open questions" are exempt. |

Checklist: problem and audience; two or more alternatives including doing nothing; reasons that can be challenged; risks with mitigations; migration steps and rollback path; numeric success criteria with a time window; named owner for each open question.
