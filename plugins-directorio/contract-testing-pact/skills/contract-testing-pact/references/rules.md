# Contract rules and checklist

## SK092-R01: literal date, time or UUID where a type matcher belongs
- In `*.pact.json`: any quoted value that is a date (`YYYY-MM-DD`, optionally followed by time and `Z`) or a UUID (8-4-4-4-12 hex).
- In Kotlin or Java files that contain `uponReceiving(`: a non-comment line with `stringValue(`, `.body(` or an escaped quote that holds such a date or UUID and lacks `stringType`, `datetime`, `date(`, `timestamp`, `uuid(`, `stringMatcher` or a regex.
- Fix: use a type, `datetime` or regex matcher.

## SK092-R05: provider has no verification test
A contract exists (a `*.pact.json` containing `"provider"`, or a file with `@Pact(`) but no Kotlin or Java file anywhere in the tree contains a verification token: `PactVerificationContext`, `PactVerificationInvocationContextProvider`, `@PactFolder`, `@PactBroker`, `@PactUrl`, `ProviderVerifier` or `verifyInteraction`.

## Manual rules
- R03: the body lists only fields the consumer reads.
- R04: at least one error case (404, 409, 500) is covered.
- R06: no real e-mail addresses, tokens or card numbers.

## Consumer side
- Each interaction uses a provider state (`given`).
- Dates, ids and timestamps use matchers, not literals.

## Provider side
- A verification test exists for each provider named in a contract.
- Every provider state has a setup handler.
- The verification reads contracts from a local folder.
