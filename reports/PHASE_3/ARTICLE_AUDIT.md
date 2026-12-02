# Phase 3 Article Audit

- **Article Pages Identified:** 65 guide/article pages using `<article class="article-main">`.
- **Existing Layout Problems:**
  - All 65 article pages load `/assets/css/pages.css` and `/style.css` without `/assets/css/v3-editorial.css`.
  - Wide margins, inconsistent callouts, and missing unified V3 editorial reading hierarchy.
- **Preserved Components:**
  - `<head>` SEO metadata, canonicals, JSON-LD schema, AdSense, analytics, cookie consent, and all article prose/tables/SVG diagrams.
- **Implementation Strategy:**
  1. Add V3 article reading layout rules to `assets/css/v3-editorial.css` (2-column desktop reading grid, `860px` prose column, crisp H1/H2/H3 hierarchy, clean tables, callouts, and mobile single-column stacking).
  2. Test on 2 representative pages (`80c-deductions-guide.html` and `how-to-use-sip-calculator-complete-guide.html`) at `1440×900`, `1280×800`, and `390×844`.
  3. Roll out `/assets/css/v3-editorial.css` to all 65 article pages safely.
