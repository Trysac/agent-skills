# Criteria and detection

Not legal advice. Regulation last verified: 2026-12-03.

## Line checks (heuristic, case-insensitive)

| Rule | Criteria | Flag when |
|---|---|---|
| SK066-R01 | 1.1.1 | an `<img` tag has no `alt` attribute |
| SK066-R02 | 1.3.1, 3.3.2 | an `<input>`, `<select>` or `<textarea>` (not type hidden, submit, button, reset, image) has no `aria-label` or `aria-labelledby`, is not on a line with a `<label`, and has no `id` matched by any `<label for=...>` in the same file |
| SK066-R03 | 3.1.1 | an `<html>` element has no `lang` |
| SK066-R04 | 1.3.1 | a heading level is skipped (for example h2 then h4); track the previous level per file |
| SK066-R05 | 2.4.4, 4.1.2 | a link with `href` or a button is empty, or its only text is "click here", "here", "read more", "more", "link" or "learn more" |
| SK066-R06 | 1.4.4 | the viewport meta has `user-scalable=no` or `0`, or `maximum-scale` of 0 or 1 |
| SK066-R07 | 2.4.3 | `tabindex` is a positive number |
| SK066-R08 | 4.1.2 | `aria-hidden="true"` is on a link, button, input, select, textarea or an element with `tabindex="0"` |

## Manual review required
- Keyboard: every function works with the keyboard only (2.1.1), no trap (2.1.2).
- Focus: visible (2.4.7), not obscured (2.4.11), logical order (2.4.3).
- Screen reader: names, roles and states make sense (4.1.2), reading order (1.3.2).
- Zoom: 200 percent text and 320 px reflow (1.4.4, 1.4.10).
- Contrast: text 4.5:1 (1.4.3), controls 3:1 (1.4.11).
- Forms: errors identified and suggested (3.3.1, 3.3.3), no redundant entry (3.3.7).
- Targets: at least 24 by 24 CSS px (2.5.8).

Mark each criterion as fail, pass (automated checks only), manual review required or not tested.
