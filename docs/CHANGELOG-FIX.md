# Emergency Fix Changelog (`adsense-fix`)

## Root Causes Resolved
1. **Missing Assets & Broken Relative Links:** Added `tools/check-assets.py` and fixed `stock-average-calculator-guide-india.html` (`/og-image.webp` -> `/og/stock-average-calculator-guide-india.jpg`). Verified all 96 HTML files, `/css/*`, `/fonts/*`, `/data/rates.js`, `/images/*`, `/og/*`, and `site.webmanifest` resolve with 0 errors.
2. **Hub Pages & Redirects (`vercel.json`):**
   - Verified all 6 category hubs live at `/guides/<slug>` (`guides/*.html`) with root-absolute asset URLs.
   - Fixed non-www host redirect (`source: "/:path*"` with `has: [{"type": "host", "value": "calculatorship.in"}]` -> `destination: "https://www.calculatorship.in/:path*"`, 301) so paths are preserved.
   - Added `tools/check-redirects.py` and verified 363 redirect rules (0 chains, 0 loops, 0 404 targets, 0 live conflicts).
3. **Caching Headers (`vercel.json`):** Removed `immutable` and 1-year `max-age` on un-versioned CSS/JS/fonts/images; set `public, max-age=3600, must-revalidate` for static assets and `public, max-age=0, must-revalidate` for HTML.
4. **Repo Hygiene:** Deleted stale `style.css`, `style.src.css`, `theme.src.js`, `calculator.js`. Confirmed internal docs and tools are excluded from Vercel deploy via `.vercelignore`.
5. **Placeholders:** Removed all visible `[AUTHOR TO ADD ...]` text from 9 public HTML pages (0 remaining `[AUTHOR TO ADD`, `TODO`, or `lorem` across all 96 deployable HTML files).
6. **Responsive Nav, Search Modal, Sidebar & Mobile Overflow (`css/editorial.css`, `guides/gold-and-sgb.html`):**
   - Added `.main-nav.is-open` mobile drawer rules, `.cs-search-modal` styles, and `.article-sidebar` / `.sidebar-card` / `.sidebar-links` styles.
   - Fixed broken `<thead>` markup in `guides/gold-and-sgb.html` and mobile header spacing so all tested pages have 0 horizontal overflow at 390px.
7. **Live Deployment Verification:** Added `tools/check-live.py <base-url>` and verified 95 sitemap URLs, CSS, fonts, redirects, 404s, 89 internal links, and headless Chrome rendering locally.
