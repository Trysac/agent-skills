# Webhook rules and checklist

## Rules (per file)
- Endpoint: the first line with `@PostMapping`, `@RequestMapping`, `@POST` or a `post(` route. The file counts as a webhook receiver if it also mentions `webhook` or `event`.
- SK088-R01 receiver without signature verification: none of `hmac`, `verify...(`, `constructEvent`, `isEqual`, `Mac.getInstance`, `signature...(` appears. Report at the endpoint line.
- SK088-R04 no deduplication by event id: none of processed events, alreadyProcessed, isDuplicate, dedup, inbox, `on conflict`, insertIgnore, putIfAbsent, setIfAbsent, existsBy...Event, seenEvents appears. Report at the endpoint line.
- SK088-R05 payment call without idempotency key: a call such as `charge|payment|refund|payout|gateway....create|charge|capture|refund|payout|pay(`, `.createCharge(`, `.chargeCard(`, `.createPayment...(`, `.capturePayment(`, or an HTTP post to `/charges`, `/payment_intents`, `/payments` or `/refunds`, with no `Idempotency-Key` (hyphen, underscore or space) from 3 lines before to 12 lines after. Skip declarations (`fun`, `import`).

## Checklist
Signature
- HMAC over the raw body, not re-serialized JSON.
- Constant-time comparison (`MessageDigest.isEqual`), never `==`.
- Signed timestamp checked against a short tolerance.
Duplicates
- Event id stored with a unique constraint before any side effect.
- A repeated event returns 2xx without repeating the side effect.
Payment calls
- Every charge, capture and refund sends an `Idempotency-Key` stable across retries, derived from order and attempt, not random per call.
Acknowledgement and order
- Event saved before the 2xx response.
- State changes compare event sequence or time with stored state.
Reconciliation
- A scheduled job compares provider records with local orders and reports differences.
- Missing events can be replayed without double effects.
