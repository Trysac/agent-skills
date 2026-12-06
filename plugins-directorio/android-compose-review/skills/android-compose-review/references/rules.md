# Compose rules and detection patterns

| Id | Detect | Fix |
|---|---|---|
| SK068-R01 | Inside a composable, `mutableStateOf` (also Int/Long/Float/Double variants, `mutableStateListOf`, `mutableStateMapOf`) not wrapped in `remember`/`rememberSaveable` on that line or the previous one | Wrap in `remember { mutableStateOf(...) }` or hoist |
| SK068-R02 | Composable parameter typed plain `List<`, `Map<`, `Set<` (or `Mutable...`) and the signature has no `@Immutable`/`@Stable` | Use `ImmutableList` or an `@Immutable` holder |
| SK068-R03 | `items(` or `itemsIndexed(` in `LazyColumn/LazyRow/LazyVerticalGrid/LazyHorizontalGrid` without `key =` | `key = { item -> item.id }` |
| SK068-R04 | `collectAsState` (not `collectAsStateWithLifecycle`) | `collectAsStateWithLifecycle()` |
| SK068-R05 | At top level of a composable body (brace depth 1): `launch`, `async`, `runBlocking`, `.enqueue(`, `.execute(`, `.newCall(`, `.openConnection(` | Move into `LaunchedEffect(key)`, an event handler or the ViewModel |
| SK068-R06 | Public (not private/internal) composable whose name starts with an uppercase letter, has no `Modifier` parameter, is not a `@Preview` and returns nothing | Add `modifier: Modifier = Modifier` and apply it to the root |
| SK068-R07 | `Image(`/`Icon(` call without `contentDescription`, or with `contentDescription = null` while clickable or within 4 lines after a Button/IconButton/IconToggleButton/FloatingActionButton | Pass a meaningful description; `null` only when decorative |
| SK068-R08 | `clickable`/`combinedClickable` chain with `.size/.requiredSize/.width/.requiredWidth/.height/.requiredHeight(<number>.dp)` where number is below 48 and no `minimumInteractiveComponentSize()` | Add `.minimumInteractiveComponentSize()` or use at least 48.dp |

## Manual checks beyond the patterns

- State is owned by the lowest common parent and passed down as values plus callbacks.
- Lambdas capturing unstable values are remembered when passed to lazy items.
- Heavy computation in the body uses `remember(key)` or `derivedStateOf`.
- Touch targets have a visible label or a semantic role for screen readers.
