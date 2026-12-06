# Flutter rules

| Id | Detect | Fix |
|---|---|---|
| SK071-R01 | `ListView(` whose call contains `children:` built with `.map(`, `List.generate(`, `for (` or `...` | `ListView.builder` with `itemCount` and `itemBuilder` |
| SK071-R02 | `shrinkWrap: true` in a list nested inside another scrollable (manual) | slivers (`CustomScrollView`) |
| SK071-R03 | A field of type `TextEditingController`, `AnimationController` or `FocusNode` with no `name.dispose()` anywhere in the file | call `.dispose()` in `dispose()` before `super.dispose()` |
| SK071-R04 | A `StreamSubscription` field with no `name.cancel()` in the file | call `.cancel()` in `dispose()` |
| SK071-R05 | `BuildContext` used after an `await` without a mounted check (manual) | `if (!context.mounted) return;` or `if (!mounted) return;` in a State |
| SK071-R06 | `IconButton(...)` call without `tooltip:`; `Image(...)`/`Image.asset|network|file|memory(...)` without `semanticLabel:` or `excludeFromSemantics:` | add a tooltip; add a semanticLabel, or `excludeFromSemantics: true` when decorative |
| SK071-R07 | `GestureDetector` not wrapped in `Semantics(button: true, label: ...)` (manual) | wrap, or use `InkWell` or a button |
| SK071-R08 | `setState` in a full-screen State rebuilds the whole `Scaffold` (manual) | move the changing part into a smaller widget |

Match calls across lines by balancing parentheses from the opening one. Order the report by severity with `file:line`, the problem and the minimal fix.
