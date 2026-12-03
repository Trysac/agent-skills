# Rules, configuration and limits

## Rules

| Id | Default | Checks |
|---|---|---|
| `name-format` | error | Name is 1-128 characters of `A-Z a-z 0-9 _ - .` (MCP 2025-11-25) |
| `name-portability` | warning | Name matches `^[a-zA-Z0-9_-]{1,64}$` |
| `name-duplicate` | error | A name is used by only one tool |
| `description-missing` | error | Tool has a non-blank description |
| `description-quality` | warning | Not short, not the tool name, not a generic phrase |
| `schema-root` | error | `inputSchema` is an object with `type: "object"` |
| `required-undefined` | error | `required` entries are strings declared in `properties` |
| `param-type-missing` | warning | Parameter declares a type, enum, const, `$ref` or combinator |
| `param-description-missing` | warning | Parameter has a description |
| `size-budget` | warning | Tool and list stay within the token budgets |

Details: [tool-names.md](tool-names.md), [input-schema.md](input-schema.md), [description-quality.md](description-quality.md), [token-budget.md](token-budget.md).

## Configuration

Defaults apply unless the user states other conventions: `minDescriptionChars` 20, `maxToolTokens` 800, `maxTotalTokens` 8000. Rule levels are `error`, `warning` or `off`; honor any the user states (for example `name-portability` off, or `param-description-missing` as error). Ask the user to confirm their conventions before applying non-default ones.

## Output

One line per finding, `severity ruleId tool path message`, then a summary such as `2 errors, 1 warnings`. The path is an RFC 6901 JSON Pointer into the file (`/tools/0/inputSchema/properties/q`). Also report the estimated token total and per-tool values.

## Input limits

Files above roughly 5 MiB or 1000 tools should be reviewed in parts; say what was covered.
