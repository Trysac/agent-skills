---
name: ai-test-reviewer
description: "Review AI-generated tests for empty assertions, tautologies, tests that only verify mocks and fake coverage, using ten written rules. Claude reads the test files and applies the checklist. Use when auditing JUnit, Kotest, MockK, Mockito, Go or JS/TS tests before merging."
---

# AI Test Reviewer

Find tests that pass whatever the code does: no assertion, a value compared with itself, a stub checked against its own return value, the class under test mocked away. Claude reads the tests and applies ten rules; no program is run and the tests are never executed.

## When to use

- "Review the tests the assistant just wrote."
- "Are these tests real or just coverage?"
- Before merging a change whose tests were generated, in Kotlin, Java, Go, TypeScript or JavaScript.

## Procedure

1. List the test files of the change: `*Test.kt`, `*Tests.kt`, `*Spec.kt`, `*IT.kt`, `*Test.java`, `*Tests.java`, `*IT.java`, `*_test.go`, `*.test.ts`, `*.spec.ts`, `*.test.js`, `*.spec.js`, `*.test.tsx`, `*.test.jsx`. Skip `build/`, `out/`, `target/`, `dist/`, `vendor/`, `node_modules/`, `testdata/` and hidden folders. Use Glob.
2. Read each file and go test by test. Apply the three mechanical rules (R01, R02, R07) exactly as defined below, then the judgment rules from [references/checklist.md](references/checklist.md) (R03 to R06, R08 to R10).
3. Confirm each finding against the code under test: a test may assert through a helper with an unusual name.
4. For each confirmed finding propose one real assertion on observable behavior (return value, state change, emitted event, thrown exception with message), or delete the test if it checks nothing worth keeping.
5. If a JaCoCo or Go coverage report exists and the user supplies it, mark coverage produced only by assertion-less tests as fake.
6. Report the verdict.

## Rules

| id | severity | rule |
|---|---|---|
| SK012-R01 | error | Every test asserts something (an assert, expect, verify, `t.Error`, or an expected exception). |
| SK012-R02 | error | No assertion compares a value with itself (`assertEquals(5, 5)`, `assertTrue(true)`). |
| SK012-R03 | error | Never assert the value a stub was told to return. |
| SK012-R04 | error | Never mock or spy the class under test. |
| SK012-R05 | error | No try/catch that swallows assertion failures; use `assertThrows`. |
| SK012-R06 | warn | A not-null check alone is not an assertion on behavior. |
| SK012-R07 | warn | A skipped test states why. |
| SK012-R08 | error | The expected value is not computed by the code under test. |
| SK012-R09 | warn | Stubs and verifies do not outnumber real assertions three to one. |
| SK012-R10 | warn | Test names describe the behavior (`test1`, `works` do not). |

## Mechanical rule definitions

Ignore text inside string literals and comments when matching.

- **R01** A test is: a function after `@Test`, `@ParameterizedTest` or `@RepeatedTest` (Kotlin/Java); `func TestXxx(t *testing.T)` (Go); `it("...")` or `test("...")` (JS/TS). It has an assertion if its body contains any of: `assert`, `Assert`, `expect`, `verify`, `fail(`, `should` (Kotest infix or `shouldBe`), `check`, `require.`, `confirmVerified`, `t.Error(f)`, `t.Fatal(f)`, `t.Fail(Now)`, `t.Run(`, or a call taking `t` first (`(t,`). A JUnit 4 `@Test(expected = ...)` also counts. Otherwise report at the line where the test starts: `test <name> has no assertion: it passes whatever the code does`.
- **R02** An equality assertion whose two arguments are the same expression once whitespace is removed: `assertEquals(a, a)`, `assertSame`, `assert.Equal(t, a, a)`, `require.Equal(t, a, a)`, `assertThat(a).isEqualTo(a)` / `isSameAs`, `x shouldBe x`, `expect(a).toBe(a)` / `toEqual` / `toStrictEqual`; also `assertTrue(true)`, `assertFalse(false)`, `expect(true).toBe(true)`. (With a leading message argument, compare the last two.)
- **R07** Report `@Disabled` / `@Ignore` without a non-empty reason string, `t.Skip()` / `t.SkipNow()` with no message, and `xit(`, `xtest(`, `xdescribe(`, `it.skip(`, `test.skip(`, `describe.skip(` with no comment on the same line.

## Report format

```
## Test review: <change>
Verdict: approve | review | reject
- SK012-R01 ServiceTest.kt:5 runsTheJob: add assertEquals(Status.DONE, sut.run())
- Deleted: <tests with nothing worth asserting>
- Coverage: <real | partly fake | not measured>
```

Also list findings as `file:line: rule severity message`, sorted by file, line, rule. Verdict: reject on any error, review on warnings only, approve when clean.

## Limits

- Reading-based and per test function; unusual structures (Kotest specs, custom assertion helpers) need confirmation before reporting.
- It never runs the tests, never measures coverage and never rewrites tests unless asked.

A version with a deterministic Python checker is available in the full marketplace: https://github.com/Trysac/agent-skills
