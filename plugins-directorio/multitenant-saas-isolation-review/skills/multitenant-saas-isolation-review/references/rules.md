# Isolation rules and checklist

## SK087-R01 query without a tenant condition
- In Java: an `@Query(...)`, `createQuery(...)` or `createNativeQuery(...)` call (take the text of the call, up to 12 lines or until its parentheses close) whose text contains neither the tenant field nor its compact form (`tenant_id` and `tenantid`, case-insensitive).
- In `.sql` files: a statement (ending at `;`, comments skipped) that starts with select, update, delete or with, and does not mention the tenant field.
- Fix: a tenant condition, a Hibernate filter or row-level security.

## SK087-R03 cache key without tenant
- `@Cacheable`, `@CachePut` or `@CacheEvict` whose annotation text (until parentheses close or 12 lines) has no tenant field; ignore `allEntries`.
- Fix: a key like `#tenantId + ':' + #id`.

## Isolation checklist by layer

Resolution of the tenant:
- [ ] One place resolves the tenant (filter, token claim, context); handlers never read it from the body.
- [ ] A request without a tenant is rejected, not served with a default.

Database:
- [ ] Every `@Query` and native query has a tenant condition, or a filter or RLS applies.
- [ ] `findAll` and `findById` are replaced by tenant-scoped methods.
- [ ] Unique indexes include the tenant column.

Cache:
- [ ] Every `@Cacheable` key contains the tenant; manual keys and key generators add it.

Queues:
- [ ] Messages carry the tenant (header or routing key); consumers set the tenant context.

Files:
- [ ] Paths start with a tenant folder and are normalised; `..` is rejected.

Threads and logs:
- [ ] A tenant `ThreadLocal` is cleared in `finally` and copied to async executors.
- [ ] Log lines carry the tenant id and never data of another tenant.
