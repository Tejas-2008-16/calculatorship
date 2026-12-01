# Phase 5 Initial Design Audit

- **Branch:** `restore/original-calculatorship-design` (commits `6303235`, `5108b0c`, `2e9ba56` intact).
- **Root Causes of Calculator CSS Problems:**
  1. Only `sip.html` had been upgraded to `.v3-calc-workspace` + `/assets/css/v3-editorial.css`; the remaining calculator pages still used `.calc-panel` without `.v3-calc-sidebar`.
  2. `/style.css` loads last in `<head>`, overriding earlier layout rules unless `/assets/css/v3-editorial.css` is linked after it.
- **Proposed Implementation Order:**
  - Stage B: Roll out `/assets/css/v3-editorial.css` and `.v3-calc-workspace` to all calculator pages.
  - Stage C: Add accessible FAQ section to `index.html`.
  - Stage D: Prioritize articles in `ARTICLE_CONTENT_PRIORITY.csv` & `RESEARCH_SOURCES.md`.
  - Stage E: Run `calc_regression.mjs`, `responsive_check.mjs`, and capture screenshots.
