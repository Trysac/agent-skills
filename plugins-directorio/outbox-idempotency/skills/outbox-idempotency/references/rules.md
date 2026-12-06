# Outbox and idempotency rules

## SK043-R01 database write and send in the same unit without outbox
A file that contains a database write (`repository.save|delete|insert|update`, `entityManager.persist|merge`, `jdbcTemplate.update|execute`) and a broker send (`kafkaTemplate|producer|rabbitTemplate|jmsTemplate` followed by `.send` or `.convertAndSend`) and no mention of `outbox`. Report at the first send line.

## SK043-R03 auto commit enabled
A non-comment line setting `enable.auto.commit` or `enable-auto-commit` to `true`. Risk: message loss or duplicate processing.

## SK043-R05 producer without acks=all or idempotence
A file that configures a producer (`KafkaProducer`, `ProducerConfig`, `bootstrap.servers`, `acks`, `enable.idempotence`) but lacks `acks` set to `all` or `-1`, or lacks `enable.idempotence` (or the config constant, or `enable-idempotence`) set to `true`. Report at the first producer line.

## Checklist
- [ ] Database state changes and the outbox event insert share the same `@Transactional` boundary; the broker send is not called inside the domain transaction.
- [ ] `enable.auto.commit=false`; offsets are committed only after idempotent processing completes.
- [ ] `acks=all` and `enable.idempotence=true`.
- [ ] Consumers deduplicate by an event id; retries use backoff; a DLQ exists.

## Recommended outbox schema

```sql
CREATE TABLE outbox_event (
    id UUID PRIMARY KEY,
    aggregate_type VARCHAR(128) NOT NULL,
    aggregate_id VARCHAR(128) NOT NULL,
    event_type VARCHAR(128) NOT NULL,
    payload JSONB NOT NULL,
    created_at TIMESTAMPTZ NOT NULL,
    published_at TIMESTAMPTZ NULL
);
```
