# i18n rules and checklist

| Rule | Finding | Typical pattern |
|---|---|---|
| R01 | visible text embedded in markup or UI calls | words between tags (`<button>Save</button>`); `placeholder`, `title`, `alt`, `aria-label`, `label` attributes with words; calls like `alert`, `setTitle`, `setText`, `setLabel`, `showToast`, `Text`, `Label` with a literal |
| R02 | concatenated translatable text | `t("..") + x`, `x + t("..")`, `$t(..) +`, `getString(..) +` |
| R03 | manual plural | `count == 1 ? "item" : "items"`, `if (n == 1) "..."` |
| R04 | date with fixed format or no locale | `toLocaleDateString()` with no locale, `Intl.DateTimeFormat()` with none, patterns such as `dd/MM/yyyy`, `%Y-%m-%d` in `SimpleDateFormat`, `ofPattern`, `strftime` |
| R05 | fixed currency symbol or number separator | `€`, `£`, `¥` next to digits or placeholders, a literal `"$"` concatenated with a price, `toFixed(2).replace(".", ",")` |
| R06 | missing keys across locale files | key in the source locale and absent in another |
| R07 | extra keys | key in a locale file and absent in the source locale |
| R08 | mismatched placeholders | `{name}` present in one locale and absent or renamed in another |

## Checklist

- R01: no literal words between tags; `<button>{t("save")}</button>`. Technical strings (ids, paths, log messages) stay as they are.
- R02: one message per sentence: `t("hello", { name })`. Word order and grammar belong to the translator.
- R03: ICU: `{count, plural, one {# item} other {# items}}`.
- R04: `toLocaleDateString(locale, options)` or `Intl.DateTimeFormat(locale, options)`; no hand-written patterns.
- R05: `Intl.NumberFormat(locale, { style: "currency", currency })`; no `"$" + price`.
- Before sending to translators: every finding fixed or marked `i18n-ignore` with a reason; keys stable, lower-case, grouped by component.
