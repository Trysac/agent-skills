# Web performance rules and checklist

## Report rules (Lighthouse JSON: each audit has an `id` and a `numericValue`)
- SK072-R01 `total-byte-weight` above the budget (default 2,000,000 bytes): `page weight is N bytes, above the budget of B bytes`.
- SK072-R06 `largest-contentful-paint` above 2500 ms; `cumulative-layout-shift` above 0.1; `total-blocking-time` above 200 ms (lab indicator for INP). Message: `LCP is N ms, above the budget of B ms` (likewise CLS, TBT).
- Budgets can be overridden by the user.

## HTML rules (tag text lower-cased, comments ignored)
- SK072-R03 an `@font-face` block without `font-display`: add `swap` or `optional`.
- SK072-R04 in `<head>`: a `<script src=...>` without `async`, `defer` or `type="module"`; or a `<link rel="stylesheet" href=...>` without `onload` and without a non-blocking `media` (absent, empty, all or screen blocks). Inline critical CSS or use a media query. Mask quoted values before testing attribute names, so a URL such as /js/async-loader.js does not hide a blocking script.
- SK072-R05 LCP candidate image: the first `<img>` with `fetchpriority="high"`, else the first `<img>`. Report if it has `loading="lazy"` or lacks `fetchpriority="high"`.

## Checklist
- Page weight under budget; unused JavaScript and CSS removed; text assets compressed (R01).
- Images: bytes under 1,000,000 by default; AVIF or WebP where savings show; sized to display size (R02).
- Fonts: every `@font-face` has `font-display`; at most 3 families (R03).
- Render-blocking: scripts and stylesheets in `<head>` handled (R04).
- LCP image is not lazy and has `fetchpriority="high"` (R05).
- LCP at most 2500 ms, CLS at most 0.1, TBT at most 200 ms (R06).
- Third-party scripts from other hosts under 100,000 bytes in total (R07).
