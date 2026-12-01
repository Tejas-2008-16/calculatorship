# Calculatorship Redesign & SEO Audit

**Date:** 2026-12-02  
**Repo:** `https://github.com/Tejas-2008-16/calculatorship` (Live: `https://www.calculatorship.in`)  
**Scope:** Audit only — no existing site files modified.

---

## 1. Project Map

- **Framework:** Static HTML5 + Vanilla CSS + Vanilla JavaScript (no Next.js, Astro, or Eleventy build step in production; all 117 pages are static `.html` files in the repository root).
- **Routing & Hosting (`vercel.json`):**
  - `cleanUrls: true`, `trailingSlash: false`.
  - Security headers (`Strict-Transport-Security`, `X-Content-Type-Options`, `Referrer-Policy`, `Content-Security-Policy-Report-Only`).
  - Cache headers: `max-age=3600` for static assets (`css|js|webp|svg|png|ico|woff2|jpg`), `max-age=0, must-revalidate` for HTML.
  - Legacy redirects from `/guides/(.*)` and category paths to `/blog`, plus non-www `calculatorship.in` -> `https://www.calculatorship.in/`.
- **Layouts & Shared Components:**
  - No templating engine at runtime; shared header, nav, footer, and cookie/search UI are duplicated across the 117 `.html` files and enhanced by `/site.js` (4,206 bytes, 114 lines).
- **Global CSS:**
  - `/style.css` (21,522 bytes, 870 lines) — single stylesheet referenced by all 117 HTML pages. Zero `<style>` blocks in HTML.
- **Calculators:**
  - `/calculators.js` (9,844 bytes, 246 lines) powers interactive calculations, DOM updates, and chart/table rendering across 31 calculator pages.
- **Blog Posts & Search:**
  - Stored as static `.html` files in the root (73 article/guide pages).
  - `/search-index.json` provides client-side search data.
- **Images & Fonts:**
  - Fonts: `/fonts/inter-latin.woff2` and `/fonts/source-serif-4-latin.woff2` loaded via `@font-face` with `font-display: swap`.
  - Root brand assets: `og-image.jpg` (50,400 bytes), `logo.svg`, `logo-dark.svg`, `logo-white.svg`, `logo-mark.svg`, `favicon.ico`, `favicon.svg`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`.
  - Article/card/hero images: `/images/` (527 files in `HEAD`, totaling 36.95 MB; **currently deleted in working tree**).
- **Metadata / Sitemap / Robots:**
  - Metadata, canonicals, and JSON-LD are hardcoded per `.html` file.
  - `/sitemap.xml`, `/robots.txt`, `/ads.txt`, `/llms.txt`, `/llms-full.txt` live in the root.

---

## 2. Page Templates & Styling

All 117 root `.html` files are styled exclusively by `/style.css`:

| Template Category | Count | Representative Files | Styling |
|---|---:|---|---|
| **Home** | 1 | `index.html` | `/style.css` |
| **Calculators Index** | 1 | `calculators.html` | `/style.css` |
| **Calculator Pages** | 31 | `sip.html`, `lumpsum.html`, `step-up.html`, `goal.html`, `budget-planner.html`, `income-tax-calculator.html`, `emi-calculator.html`, `ppf-calculator.html`, `fd-calculator.html`, `nps-calculator.html`, etc. | `/style.css` + `/calculators.js` |
| **Blog Index** | 1 | `blog.html` | `/style.css` |
| **Articles / Guides** | 73 | `80c-deductions-guide.html`, `income-tax-slabs-india-2026.html`, `mutual-fund-taxation-india-complete-guide.html`, etc. | `/style.css` |
| **Trust & Editorial** | 4 | `about.html`, `contact.html`, `editorial-policy.html`, `corrections.html` | `/style.css` |
| **Legal & Utility** | 6 | `privacy.html`, `terms.html`, `disclaimer.html`, `cookies.html`, `sitemap.html`, `404.html` | `/style.css` |

---

## 3. Dark-Mode Audit

- **`style.css`:** 0 occurrences of `prefers-color-scheme`, `color-scheme`, `data-theme`, `dark-mode`, or `theme-toggle`. The stylesheet is already light-mode only.
- **`site.js` & `calculators.js`:** 0 dark-mode or theme-toggle references.
- **HTML Files:**
  - `cumulative-fd-calculator.html` and `sgb-calculator.html` contain `data-theme` attributes.
  - All other 115 HTML files have no dark-mode classes or theme toggles.
- **Brand Assets:** `logo-dark.svg` (448 bytes) and `logo-white.svg` (777 bytes) exist in root alongside `logo.svg`.

---

## 4. AI-Generated & Static Images Audit

- **Working Tree Anomaly (Critical):** All 527 files under `/images/` are currently marked `deleted` in `git status` (unstaged). In `HEAD`, `/images/` contains **527 files totaling 36.95 MB**:
  - `*-card.webp`: 65 files
  - `*-og.jpg`: 64 files
  - `*-hero-*.webp` (`-480`, `-768`, `-1200`): 141 files
  - Other/un-suffixed `.webp` / `.png` illustrations: 257 files
- **Root Images:**
  - `og-image.jpg` (50,400 bytes) — default OpenGraph fallback.
  - `logo.svg` (757 B), `logo-dark.svg` (448 B), `logo-white.svg` (777 B), `logo-mark.svg` (534 B).
  - `favicon.ico` (2,671 B), `favicon.svg` (511 B), `apple-touch-icon.png` (1,184 B), `icon-192.png` (1,265 B), `icon-512.png` (3,935 B).

---

## 5. Responsive Audit (320px – 1536px)

- **Viewport Meta:** Present on all 117/117 HTML pages.
- **Overflow / Fixed Widths:**
  - `0` occurrences of `100vw` in `style.css`, `site.js`, `calculators.js`, or any HTML file.
  - `0` fixed widths `> 320px` in `style.css`.
- **Breakpoints in `style.css`:**
  - Only `@media (max-width: 1024px)` (x2) and `@media (max-width: 768px)` (x1).
  - **Gap (Medium):** No dedicated `< 480px` / `320px–375px` mobile breakpoint for dense calculator input grids, comparison tables, or navigation wrapping on small viewports.

---

## 6. SEO & Core Web Vitals Audit

- **Canonical URLs:**
  - 117/117 pages have `<link rel="canonical">` using `https://www.calculatorship.in/...` (clean URLs, no `.html` extension, no non-www canonicals).
  - **Redirect Bug in `vercel.json` (High):** The non-www to www redirect (`source: "/(.*)"` -> `destination: "https://www.calculatorship.in/"`) drops the request path and redirects all non-www deep links to the homepage instead of preserving `/:path*`.
- **Titles, Descriptions & H1s:**
  - 117/117 pages have `<title>`, `<meta name="description">`, and **exactly 1 `<h1>`**.
- **Structured Data (High):**
  - Only **1** `WebSite` JSON-LD block was detected across all 117 files. `Article`, `BreadcrumbList`, `FAQPage`, and `SoftwareApplication` / `WebApplication` schemas are missing from article and calculator pages.
- **Crawling & Monetization Files:**
  - `robots.txt`: Valid, allows all major bots and AI crawlers, points to `https://www.calculatorship.in/sitemap.xml`.
  - `ads.txt`: Present (`google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0`).
- **Image Attributes:**
  - 117/117 pages have `alt` attributes and explicit `width`/`height` on `<img>` tags (good for CLS).
- **Core Web Vitals Risks:**
  - **Fonts:** Self-hosted `woff2` (`Inter` + `Source Serif 4`) with `font-display: swap` — low risk.
  - **JS Size:** First-party JS is tiny (`site.js` 4.2 KB, `calculators.js` 9.8 KB). Third-party AdSense (`adsbygoogle.js`) and GA4 (`gtag.js`) are the main main-thread/LCP/CLS risks.
  - **Cache-Control:** Static assets in `vercel.json` have `max-age=3600` (1 hour) instead of `immutable` long-term caching (`max-age=31536000`).

---

## 7. Severity Summary & Proposed Order of Work

1. **[Critical] Restore or clean up `/images/` in working tree:** Verify why 527 tracked images are deleted in git working tree before any deploy.
2. **[High] Fix `vercel.json` non-www redirect:** Preserve path (`https://www.calculatorship.in/$1` or `:path*`) so non-www deep links don't 301 to `/`.
3. **[High] Add Structured Data:** Inject `Article`, `BreadcrumbList`, and `FAQPage` JSON-LD on articles, and `WebApplication` / `BreadcrumbList` on calculators.
4. **[Medium] Mobile Responsive Polish (`320px–414px`):** Add `< 480px` rules in `style.css` for calculator inputs, tables (`overflow-x: auto`), and nav tap targets (`>= 44px`).
5. **[Low] Clean up residual `data-theme` attributes:** Remove `data-theme` from `cumulative-fd-calculator.html` and `sgb-calculator.html` during the light-UI redesign.
6. **[Low] Cache-Control optimization:** Increase static asset `Cache-Control` in `vercel.json` for fingerprinted/versioned assets.
