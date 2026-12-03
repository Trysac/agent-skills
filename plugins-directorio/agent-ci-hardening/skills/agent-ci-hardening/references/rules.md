# Rules R01 to R04 (GitHub Actions)

## R01 permissions

Without a `permissions:` block the token gets the repository default, often read and write. `permissions: write-all` is the same on purpose.

Fix: add at the top level

    permissions:
      contents: read

then grant `pull-requests: write` or similar per job only when a step needs it.

## R02 action pinning

`uses: owner/action@v4` follows a tag. Tags and branches can be moved by whoever controls the action repository. A full 40 character commit SHA cannot.

Fix: `uses: owner/action@<40 hex> # v4`. Local actions (`./path`) and `docker://` references are not reported.

## R03 pull_request_target with PR checkout (critical)

`pull_request_target` runs in the context of the base repository with its secrets and a write token. Checking out `github.event.pull_request.head.*` or `github.head_ref` runs the contributor's code with those powers.

Fix: use `pull_request` for builds and tests. If you need the privileged trigger, never check out or run PR code in that workflow. Split into an unprivileged build and a privileged step that only reads its artifact as data.

## R04 untrusted input in run

`${{ github.event.* }}` is expanded before the shell sees it. A crafted title that closes the quote and appends a command becomes part of the script.

Fix: map the value to an environment variable and quote it.

    env:
      TITLE: ${{ github.event.pull_request.title }}
    run: echo "$TITLE"

## Detection details (how to apply the rules by reading)

- Skip comment lines. A line is a comment when its first non-space character is `#`.
- R01a: report once, at the `jobs:` line, when there is no top-level `permissions:` line and no `permissions:` line inside any job. Message: no permissions block, so the token keeps the default scopes.
- R01b: report a line `permissions: write-all` (any indentation).
- R02: for each `uses:` (also `- uses:`), take the value without quotes and without a trailing comment. Skip values starting with `./` (local) or `docker://`. The reference is the text after the last `@`. Report when there is no `@`, or the reference is not exactly 40 characters of lowercase hex.
- R03: only when the file contains `pull_request_target`. Report a `ref:` or `repository:` line (also `- ref:`) that contains `github.event.pull_request.head.`, `github.head_ref` or `refs/pull/`.
- R04: inside a `run:` value, whether single line or a `|` / `>` block (the block ends at the first non-blank line indented no deeper than the `run:` key), report each line containing `${{ github.event.` or `${{ github.head_ref`.
