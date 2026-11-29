# CalculatorShip — Static Performance & Resource Audit (`PERFORMANCE_AUDIT.md`)

**Audit Date:** 27 November 2026  
**Measurement Method:** Static asset sizing, SHA-256 font analysis, DOM critical-CSS diffing, Phase 0 Playwright render metrics (`phase0_live_report.json`).  
**Measurement Limitation (Per Part 7):** Live Core Web Vitals (LCP, INP, CLS scores via Chrome Lighthouse / PageSpeed Insights) **cannot be claimed prior to measurement**. Live Lighthouse runs against localhost / post-redesign builds are scheduled for **Phase 7**.

---

## 1. Asset Weight & Delivery Inventory

| Asset | Exact Size on Disk | HTML References | Observed Issue / Optimization Opportunity |
|---|---|---|---|
| `style.css` / `style.src.css` | `31,510 B` / `39,692 B` | `155 / 155` | Loaded non-blocking via `media="print" onload="this.media='all'"` + `<noscript>`, **but** causes style shifts if `#critical-css` lacks tokens |
| `<style id="critical-css">` (in `<head>`) | ~`1,950 B` inline per HTML | `155 / 155` | Defines only **`18`** CSS variables out of **`43`** in `style.src.css`; omits `--surface`, `--surface-card`, `--bg-elevated`, `--emerald*`, `--color-primary`, `--shadow-*`, `--radius-*` used in inline HTML attributes |
| `theme.js` / `theme.src.js` | `14,557 B` / `16,765 B` | `155 / 155` | Properly uses `defer` (`0` render-blocking JS from `theme.js`) |
| `fonts/inter.woff2`, `inter-regular.woff2`, `inter-semibold.woff2` | All **3** = **`48,256 B`** (`sha256=3100e775e8616cd2`) | `146` preload `/fonts/inter.woff2`; `@font-face` asks for `inter-regular` & `inter-semibold` | **CRITICAL DOUBLE-FETCH BUG:** All 3 font files are **byte-identical**, yet `@font-face` (`style.src.css:7–23`) lists `inter-regular.woff2` & `inter-semibold.woff2` first while **0 pages preload them** and `146` pages preload `/fonts/inter.woff2`! Result: browser downloads `inter.woff2` via preload AND downloads duplicate bytes for `inter-regular.woff2` / `inter-semibold.woff2` on cold visit. **9** pages lack any font preload (`cumulative-fd-calculator`, `sgb-calculator`, `sitemap`, `6` `guides/*.html`) |
| `search-index.json` | `76,393 B` (`153` items) | Lazy-fetched only on search open | Well architected (on-demand fetch, `0 B` cost on initial load) |
| `og-image.webp` / `og-image.png` | `78,680 B` / `85,654 B` | `155` OG + `1` `<img>` in `stock-average` (`loading="lazy"`) | `og-image.png` is unused (`0` refs); keep `og-image.webp` (`1200x630`) |
| `logo-light.svg` / `logo-dark.svg` | `1,296 B` / `1,221 B` | `155 / 155` (swap on dark theme) | Lightweight SVG (`width="196" height="34"` prevents CLS); legacy `logo.svg` & `logo-footer.svg` unused (`0` refs) |
| `calculator.js` & `advertising/*` | `28,829 B` + `~6.2 KB` | `0 / 155` | Dead code on disk (`0` network impact, remove/archive cleanly to avoid repo confusion) |

---

## 2. Third-Party Script & HTML Document Bloat Findings

1. **Duplicate GA4 Scripts (`17` Files):**
   - `nifty-50-index-fund-guide-india.html:9–22`, `what-happens-if-you-miss-sip-payment.html:9–23`, `sitemap.html`, and `14` other guides repeat both the deferred `gtag/js` loader and inline `gtag('config', 'G-0C93Q0VBQP')` block **twice** (`4` GA4 `<script>` blocks per page), inflating `dataLayer` initialization and violating consent gating on the inline call.
2. **Global `adsbygoogle.js` on Non-Content / Error Templates:**
   - All **155** pages embed async `adsbygoogle.js?client=ca-pub-7598871729388798`, including `404.html:7` and legal pages (`privacy`, `terms`, `cookies`, `disclaimer`). Removing AdSense script from `404.html` eliminates wasted network requests on error hits and aligns with AdSense policy.
3. **Oversized Static HTML Documents:**
   - `blog.html` is **`190,671 B` (`190.7 KB` uncompressed)** due to `134` verbose inline-styled `.article-card-item` blocks containing repeated long inline `<p>` attributes and Category spans. Normalizing CSS classes (`.article-card-desc`, `.meta-cat`) cuts HTML transfer size substantially without removing cards or links.
   - `index.html` (`54,692 B`) embeds full JSON-LD, 10-row SSR schedule, and verbose guides; cleaning redundant inline style strings shrinks first-byte size cleanly.

---

## 3. Core Web Vitals Risk Assessment (Hypotheses for Phase 7 Verification)

| Metric | Primary Static Risk Identified | Planned Remediation | How to Verify in Phase 7 |
|---|---|---|---|
| **CLS** (Cumulative Layout Shift) | (a) `theme.src.js:153–178` **dynamically injects `.calc-preset-strip`** above sliders after `DOMContentLoaded`, shifting slider & output rows downward post-FCP; (b) `theme.src.js:310–351` injects `.calc-actions-row` (`Copy result summary`) dynamically inside `.calc-summary-card`; (c) `#critical-css` omits `25` CSS vars (`--bg-elevated`, `--surface-card`), causing color/spacing shifts before `style.css` parses; (d) `.cs-cookie-sheet` / `.calc-hero` layout shift when `.calc-switcher-wrapper` margin overlaps. | Pre-render `.calc-preset-strip` and `.calc-actions-row` in static HTML OR reserve exact container geometry; synchronize `#critical-css` variables with `tokens.css`; unify single `/fonts/inter.woff2` `@font-face` + preload across all `155` pages. | Measure live desktop (`1440px`) and mobile (`375px`) CLS via Chrome DevTools Performance trace / Lighthouse in Phase 7 (target `<= 0.05`). |
| **LCP** (Largest Contentful Paint) | Above-the-fold text (`H1` / `.calc-grid`) relies on `Inter` webfont download; mismatched `inter-regular.woff2` / `inter.woff2` causes duplicate font download delaying crisp font swap; inline JS scripts execute at bottom cleanly (`0` render-blocking external JS except `adsbygoogle` `async`). | Standardize `@font-face` (`weight: 400 700`) and single `/fonts/inter.woff2` `<link rel="preload">` across all **155** pages (`+9` missing pages fixed) — cutting font requests by 66% on first visit. | Measure cold-cache mobile Lighthouse LCP before and after Phase 3 font/CSS cleanup. |
| **INP** (Interaction to Next Paint) | Heavy calculators compute `10–30`-year loops synchronously inside `input` listeners (`setTimeout(sliders.forEach, 0)` on `theme.src.js:137` runs inside every keystroke + calculator `innerHTML` full table rebuilds). | Cache DOM lookups, avoid unnecessary `setTimeout` slider broadcast sweeps across unrelated sliders, clamp inputs cheaply before loop execution (`1`–`40` yrs bounded so bad manual input like `999999` years cannot freeze browser UI). | Stress-test rapid typing/sliding across all 31 tools in Phase 7 Chrome QA (especially EPF, SIP, EMI, Step-Up) for `< 50ms` event latency. |
