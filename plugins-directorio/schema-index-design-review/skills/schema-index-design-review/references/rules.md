# Schema rules and checklist

## SK073-R01 table without primary key
A `CREATE TABLE` (also `CREATE <kind> TABLE`, `IF NOT EXISTS`) with no column-level `PRIMARY KEY` and no table-level `[CONSTRAINT x] PRIMARY KEY (...)`. Message: `table T has no primary key`, reported at the statement's first line.

## SK073-R02 foreign key without supporting index
A foreign key is `[CONSTRAINT x] FOREIGN KEY (cols)` or a column with `REFERENCES`. It is supported when some index on the same table starts with the same columns, in order. Indexes are: primary key, `UNIQUE` (column or table level), and `CREATE [UNIQUE] INDEX ... ON table (cols)`. Message: `foreign key (cols) of T has no supporting index`.

## SK073-R03 duplicate or prefix index
Consider only explicit non-unique `CREATE INDEX` statements. An index is a finding when another index on the same table has the same columns, or begins with its columns (the first is a leading prefix of the second). For two identical indexes, report the later one (or the explicit one when the other is a key or unique constraint). Message: `index X on T (cols) duplicates or is a prefix of Y`. Unique indexes are never reported because they enforce uniqueness.
Normalise names: lower case, remove quotes, drop the schema prefix.

## Modeling checklist
- Every table has a primary key; prefer a stable surrogate or a truly unique natural key.
- Every foreign key column has an index that starts with it.
- No index repeats another or is the leading part of a wider one (unless it enforces uniqueness).
- Each query with WHERE or JOIN has an index whose first column is one it filters or joins on.
- In a composite index, put the columns your queries always filter first.
- Money is DECIMAL or integer minor units, never FLOAT; dates are DATE or TIMESTAMP, never text.
- Columns that every query requires are declared NOT NULL.
- New indexes slow writes: justify each one with a concrete query.
