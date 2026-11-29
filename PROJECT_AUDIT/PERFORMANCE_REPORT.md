# PERFORMANCE REPORT — Phase 7

**Audit Date:** 2026-11-29  

---

## 1. Asset & Rendering Budget (Measured Locally)
- **Critical CSS Inlined:** `155 / 155` pages inline `<style id="critical-css">` and load `/style.css?v=8.0` (39,933 B) asynchronously (`media="print" onload="this.media='all'"`) with `<noscript>` fallback.
- **Self-Hosted Fonts:** `fonts/inter.woff2`, `fonts/inter-regular.woff2`, `fonts/inter-semibold.woff2` (48,256 B each) preloaded locally with zero external Google Fonts requests (note: live production currently 404s until `research-rewrite` is deployed).
- **JavaScript Payload:** Single shared `/theme.js?v=8.0` (22,076 B) + `search-index.json` (76,393 B, fetched lazily only on search modal open) + inline calculator script. Zero heavy JS frameworks.
- **Immutable Static Caching (`vercel.json`):** `public, max-age=31536000, immutable` on `css|js|webp|svg|png|ico|woff2`.

## 2. Lighthouse / PageSpeed Insights Note
- `lighthouse` CLI is not installed in this local environment; per project rules, no synthetic Lighthouse scores are invented. Live PageSpeed Insights / Lighthouse verification is flagged as `NOT VERIFIED` in Phase 9 until run against the deployed `research-rewrite` build.
