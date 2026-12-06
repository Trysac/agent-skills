# Strangler plan template

```text
Goal: <what the refactor achieves>
Module: <package or folder>
Seam: <interface or facade that callers will use>
Routing switch: <flag or configuration that selects old or new path>

Step 1: Characterize current behaviour
- Verify: <command that runs the characterization tests>
- Rollback: <remove the new tests or revert the commit>
Step 2: Introduce the seam
- Verify: <command>
- Rollback: <action>
Step 3: Route a small slice through the new path
- Verify: <command>
- Rollback: <switch the routing flag back to the old path>
Step 4: Run old and new in parallel and compare
- Verify: <command that compares outputs>
- Rollback: <action>
Step 5: Remove the old path
- Verify: <command>
- Rollback: <revert the removal commit>
```

## Step checklist
- The step changes one thing and can be reviewed alone.
- It has a `Verify:` line with a command that fails when the step is wrong.
- It has a `Rollback:` line that restores the previous state.
- Characterization tests exist before behaviour moves.
- The routing switch defaults to the old path until the comparison is clean.
- Singletons and static access on the path are replaced by injected dependencies first.
