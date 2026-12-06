# Solidity rules and checklist

## Rules (line-based, comments and strings ignored)
- SK086-R01 external call before a state update: within one function, a low-level `.call{...}(` or `.call(` appears on a line and a later line assigns to a state variable (an assignment `x = ...`, `x += ...` whose base name is not a local variable declared in the function). Report at the call line: `external call before a state update`. Reentrancy guard modifiers are not honoured by this heuristic: check them by hand.
- SK086-R03 `tx.origin` used to authorize: a line with `tx.origin` that is in a comparison (`==`, `!=`) or inside `require(`, `if (` or `assert(`. Message: `tx.origin used to authorize`.
- SK086-R06 unchecked low-level call result: a `.call(` line outside `require`, `assert`, `if` or `return`, whose result is not captured; or one captured in `(bool ok, ...) =` where `ok` is never used in a later `require`, `assert`, `if` or `return` in the same function. Message: `return value of call is not checked`.

## Review checklist
1. State changes happen before external calls (checks, effects, interactions).
2. Every low-level call result is captured and checked.
3. Authorization uses `msg.sender`, never `tx.origin`.
4. Every external function that changes state has an access modifier or a sender check.
5. Every `unchecked` block has a comment that proves the arithmetic cannot overflow.
6. `delegatecall` targets are fixed, not caller-supplied.
7. `selfdestruct` is absent or restricted.
8. Privileged roles are listed, minimal and documented.

This list is a preparation aid, not an audit.
