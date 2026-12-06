---
name: solidity-contract-review
description: "Defensive static review of your own Solidity contracts: reentrancy, access control, unchecked arithmetic and unsafe calls. Reads .sol files only. Use when reviewing your own Solidity contracts before a deployment or audit."
---

# Solidity contract review

Defensive static review of your own Solidity contracts: reentrancy, access control, unchecked arithmetic and unsafe low-level calls. Claude reads `.sol` files only; it never deploys, signs, queries a node or analyses someone else's contract.

## When to use

- "Review my Solidity contract" or "look for reentrancy."
- A `.sol` file uses `call{value:`, `delegatecall` or `tx.origin`.
- External functions lack an access modifier, or arithmetic sits in `unchecked`.

## When NOT to use

- Contracts you do not own.
- A replacement for a professional audit or formal verification: this is a pre-audit check.
- Deploying or testing on a chain.
- Languages other than Solidity.
- Off-chain payment webhooks: use webhook-payment-idempotency-review.

## Procedure

1. Confirm the contracts belong to the user.
2. Read each `.sol` file, ignoring comments and string literals. Apply SK086-R01, R03 and R06 from [references/rules.md](references/rules.md).
3. Read every finding in context; discard false positives.
4. Walk through the checklist in `references/rules.md` (checks-effects-interactions, access control, `delegatecall`, `selfdestruct`, roles).
5. Propose minimal fixes with a short example.
6. Report `file:line: RULE message` and remind the user the report does not replace an audit.

A version with a deterministic checker is available in the full marketplace: https://github.com/Trysac/agent-skills
