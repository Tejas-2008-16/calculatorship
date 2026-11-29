# HTML RENDERING AUDIT — Phase 1

**Audit Date:** 2026-11-29  
**Scope:** All 155 HTML files in repository + Chrome browser verification on 4 live representative pages  

---

## 1. Initial HTML vs JavaScript-Dependent Content (All 155 Pages)

| Check | Result | Evidence |
|---|---|---|
| Missing `<header>` | **0 / 155** | Every page delivers full static header & nav in initial HTML |
| Missing `<nav>` | **0 / 155** | Primary navigation is static HTML |
| Missing `<main>` | **0 / 155** | Semantic `<main id="main-content">` present on all pages |
| Missing `<footer>` | **0 / 155** | Full footer with trust/policy links in initial HTML |
| Missing `<h1>` / Multiple `<h1>` | **0 / 0** | Every page has exactly 1 `<h1>` in initial HTML |
| Pages < 300 visible words | **0 / 155** | All pages contain substantial static text without JS |
| CSS `opacity: 0` / `visibility: hidden` scroll traps | **0** | Verified across `style.src.css` |
| Inlined `<style id="critical-css">` | **155 / 155** | Above-the-fold styles inline in `<head>` |
| `<noscript><link href="/style.css?v=8.0" rel="stylesheet"/></noscript>` | **155 / 155** | Non-JS stylesheet fallback present on all pages |
| `calculator.js` usage | **0 / 155** | Legacy file; calculators use inline `<script>` + `theme.js` |

### Dynamic DOM Manipulation Breakdown
- **21 pages** use `.innerHTML` in inline `<script>` blocks strictly for **calculator output tables, SVG charts, and `contact.html` form status feedback**—never for article titles, headings, or educational body copy.
- `blog.html` (268 static card/tag elements) and `calculators.html` render their full directories in initial HTML; `search-index.json` is used only to power the optional interactive search modal in `theme.src.js`.
- **6 `display:none` elements** outside forms/nav are secondary calculator tabs (`cagr-vs-xirr-vs-absolute-return-guide-india.html`, `stock-average-calculator-guide-india.html`), conditional field groups (`salary-hike-calculator.html`), or error/note containers.

---

## 2. Browser Verification (Chrome DevTools, Live Site)

Tested 4 representative pages on `https://www.calculatorship.in/`:
1. **`/` (SIP Calculator):** 0 JS runtime errors. Default outputs (`₹12,00,000` invested, `₹11,23,391` growth, `₹23,23,391` total) and live input update (`₹20,000/mo` → `₹46,46,782` total) rendered cleanly without `NaN` or `Infinity`.
2. **`/income-tax-calculator`:** 0 JS runtime errors. Regime comparison (`New: ₹97,500`, `Old: ₹1,40,400`, `New saves ₹42,900`) rendered cleanly.
3. **`/80c-deductions-guide`:** 0 JS runtime errors. H1, TOC, Related Guides sidebar, and full article text rendered cleanly.
4. **`/blog`:** 0 JS runtime errors. Search filter, category buttons (`All (134)`), and guide cards rendered cleanly.

### Console / Network Issues Observed on Live Site
- **Font 404s:** `/fonts/inter.woff2`, `/fonts/inter-regular.woff2`, and `/fonts/inter-semibold.woff2` returned `404` on live production (files exist locally in `fonts/` on `research-rewrite`).
- **Report-Only CSP Notices:** `Content-Security-Policy-Report-Only` in `vercel.json` does not yet list `https://static.cloudflareinsights.com` (Cloudflare Insights `beacon.min.js`) or Google Ad Traffic Quality / reCAPTCHA frame domains (`ep1/ep2.adtrafficquality.google`, `www.google.com/recaptcha/api2/aframe`).
- **Minor Header Note:** On desktop, the mobile menu header (`Navigation` + `×` close button) was visible inline in the primary nav bar (no overlap, to be addressed in Phase 6 CSS/UX).
- **138 Empty `<noscript></noscript>` Tags:** Leftover empty tags in `<head>` (harmless, can be cleaned in Phase 7).
