# Java 21 equivalences and checklist

## Pre-change checklist
- [ ] Target JDK release is 17 or 21 in the build file.
- [ ] Candidate POJO has no `@Entity`, `@Table`, `@MappedSuperclass` or `@Embeddable` (R07).
- [ ] Candidate POJO is `final`, has no superclass and exposes no setters (R01).
- [ ] An `instanceof` pattern variable does not shadow an existing local (R02).
- [ ] A `switch` has no intentional fall-through between non-empty cases (R03).
- [ ] `synchronized` blocks are audited for blocking I/O before enabling virtual threads (R06).

## Rules

| Rule | Detect | Java 21+ equivalent | Safety |
|---|---|---|---|
| SK034-R01 | `final class` with `private final` fields and no `void setX` | `public record Name(...) {}` | safe |
| SK034-R02 | `if (x instanceof T) { T v = (T) x; }` | `if (x instanceof T v) { ... }` | safe |
| SK034-R03 | `switch (k)` with `break;` | `switch (k) { case A -> ...; }` expression | safe |
| SK034-R04 | `abstract class` with only final subclasses | `sealed class Base permits ...` | review |
| SK034-R05 | `Executors.newFixedThreadPool` or `newCachedThreadPool` with blocking I/O | `Executors.newVirtualThreadPerTaskExecutor()` | review |
| SK034-R06 | `synchronized` in a file that does socket, HttpClient, stream, `Thread.sleep` or `openStream` I/O | `ReentrantLock` around blocking I/O | unsafe |
| SK034-R07 | `@Entity`, `@Table`, `@MappedSuperclass`, `@Embeddable` or a mutable bean about to become a record | keep as class, or a separate DTO record | unsafe |
| SK034-R08 | `"line1\n" + "line2\n"` | text block `""" ... """` | safe |
