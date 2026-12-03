# Rules

| Rule | Field | Problem | Fix |
|---|---|---|---|
| SK022-R01 | name | Several CRUD tools act on one object | One `manage_<object>` tool with an `action` enum |
| SK022-R02 | name | Generic name (`get_data`) or no leading verb | `verb_object`, for example `search_orders` |
| SK022-R03 | description | Under 30 characters, or no `Use when` | Say what it does, when to use it, what it is not for |
| SK022-R04 | inputSchema | Listing tool without limit or cursor | Add `limit` and `cursor`, document the default page size |
| SK022-R05 | errorExamples | Error without cause or next step | What failed, why, what to try |
| SK022-R06 | tools | More than 20 tools | Consolidate by user intent |
| SK022-R07 | inputSchema | Parameters repeat the object name, or a fixed set has no enum | Drop the prefix, add `enum` |

## Granularity

Too fine: `create_order`, `get_order`, `update_order`, `delete_order`, `list_orders` cost five definitions. One `manage_order` with an `action` enum costs about one and a bit.

Too coarse: a single `do_everything(command)` hides intent and makes the schema useless. Keep tools that have different risks apart (read versus delete).

## Consolidation, safely

1. Group tools sharing an object.
2. Map each old tool to an action value. Nothing is dropped.
3. Union the parameters; mark the ones needed by only some actions in the description.
4. Keep destructive actions visible in the description.

## Detection details for R02, R03, R04 and R06 (apply when reading a tools list)

Names are converted to snake case first (camelCase boundaries become `_`, lowercase) and split on `_`, `.` or `-`; the first part is the verb.

- **R02**: flag the name when it is generic: one of get, fetch, do, handle, process, run, execute, call, manage, use, tool, action, perform, optionally followed by `_` and one of data, info, stuff, thing(s), item(s), object(s), resource(s), result(s), it, all, any, request, query, task(s), action(s), operation. Otherwise flag when the first part is not a verb from this list: add refund charge pay notify escalate assign analyze append apply approve archive attach audit build cancel check clone close commit compare compile configure connect convert copy count create delete deploy describe detach detect disable download edit enable estimate evaluate execute explain export extract fetch filter find fork format generate get grant import index insert install invite join launch link list load lock log lookup manage map merge modify monitor move open parse patch pause ping post preview publish pull push put query read refresh register reject reload remove rename render reopen replace reply report request reset resolve restart restore resume retry review revoke rollback run save scan schedule search send set share show sign start stop submit subscribe summarize sync tag test toggle track transfer translate trigger unlink unlock unsubscribe update upload validate verify view watch write.
- **R03**: flag when the description is shorter than 30 characters, or when it does not tell the model when to use the tool: no phrase such as `use this when`, `use to`, `use for`, `use if`, `use before`, `use after`, `call this when`, `when the user`, `when you`, `prefer`, `only when`, `only for`.
- **R04**: a listing tool (first part list, search, find, query, browse or enumerate; or a name starting `get_all`, `get_list`, `fetch_all`, `fetch_list`) whose input schema has no parameter named limit, page_size, per_page, max_results, cursor, page, offset, next_token, page_token, after, top, first, take or skip.
- **R06**: more than 20 tools in the list (use the limit the user states, if any).
