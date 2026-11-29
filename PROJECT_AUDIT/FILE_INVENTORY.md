# FILE INVENTORY — Calculatorship Repository

**Generated:** 2026-11-29  
**Git Commit:** `edd919066a0a93a568ef886e64a4e60eaf586ebc` (`research-rewrite`)  

---

## 1. File Counts by Extension (Excluding `.git`, `node_modules`, `__pycache__`)

| Extension | Count | Notes |
|---|---:|---|
| `.md` | 188 | Research docs (`research/`), legacy audits, skills, README |
| `.html` | 155 | Public pages (root + `guides/`) |
| `.py` | 100 | Automation, audit, and verification scripts (`scripts/`, `tests/`, root) |
| `.js` | 8 | `theme.js`, `theme.src.js`, `calculator.js`, `sw.js`, `advertising/*.js`, `tests/calculators.test.js` |
| `.json` | 8 | `vercel.json`, `search-index.json`, and config/data JSONs |
| `.txt` | 5 | `robots.txt`, `ads.txt`, `llms.txt`, `llms-full.txt`, `c41c09e2f8a44b199d7a3c5e81f2d6b4.txt` |
| `.svg` | 5 | `favicon.svg`, `logo.svg`, `logo-light.svg`, `logo-dark.svg`, `logo-footer.svg` |
| `.csv` | 5 | Inventory/audit CSVs |
| `.css` | 3 | `style.css`, `style.src.css`, plus 1 other CSS file |
| `.bak` | 3 | Backup files |
| `.woff2` | 3 | Self-hosted fonts in `fonts/` (including `inter.woff2`) |
| `.mjs` | 2 | ES module scripts |
| `.ico` / `.png` / `.webp` / `.xml` / `(no ext)` | 5 | `favicon.ico`, `og-image.png`, `og-image.webp`, `sitemap.xml`, `_redirects` |

---

## 2. File Counts by Top-Level Directory

| Directory | File Count | Purpose |
|---|---:|---|
| `(root)` | 197 | 149 HTML pages, core CSS/JS, SEO/config files, legacy audit MDs |
| `research/` | 139 | Primary-source research files for rewritten articles/calculators |
| `scripts/` | 93 | Python build, audit, and content-generation scripts |
| `audit/` | 18 | Previous audit outputs |
| `reports/` | 9 | Previous verification/audit reports |
| `advertising-backup/` | 6 | Legacy advertising backup (`restoration-guide.md`, etc.) |
| `guides/` | 6 | 6 category guide pages (`budgeting-and-salary.html`, `fd-and-fixed-income.html`, `gold-and-sgb.html`, `loans-and-emi.html`, `sip-and-mutual-funds.html`, `tax-planning.html`) |
| `advertising/` | 5 | `client-service-worker.js`, `config.js`, `manage-modes.py`, `README.md`, `register.js` |
| `.agents/` | 4 | Workspace agent skills (`calculatorship-design-system`, `humanizer`, `write-article`) |
| `tests/` | 4 | `calculators.test.js`, `site_audit_suite.py`, `final_verification_test.py`, `test_redirects.py` |
| `fonts/` | 3 | Webfont files (`.woff2`) |
| `data/` | 2 | Data files |
| `docs/` | 2 | Documentation |
| `frontend design skill/` | 1 | Design skill reference |
| `skills/` | 1 | `write-article/SKILL.md` |

---

## 3. HTML Page Breakdown (155 Total)

- **Hubs / Landing Pages (4):** `index.html`, `calculators.html`, `blog.html`, `sitemap.html`
- **Trust & Policy Pages (9):** `about.html`, `author.html`, `contact.html`, `cookies.html`, `corrections.html`, `disclaimer.html`, `editorial-policy.html`, `privacy.html`, `terms.html`
- **Utility Pages (1):** `404.html` (`noindex, follow`)
- **Calculators & Interactive Tools (31):** Including `index.html` (SIP), `emi-calculator.html`, `income-tax-calculator.html`, `ppf-calculator.html`, `epf-calculator.html`, `nps-calculator.html`, `fd-calculator.html`, `cumulative-fd-calculator.html`, `swp-calculator.html`, `sgb-calculator.html`, `cagr-calculator.html`, `compound-interest-calculator.html`, `salary-hike-calculator.html`, `in-hand-salary-calculator.html`, `hra-calculator.html`, `gratuity-calculator.html`, `gst-calculator.html`, `lumpsum.html`, `step-up.html`, `goal.html`, `budget-planner.html`, `financial-independence-planner.html`, `home-affordability-planner.html`, `emi-prepayment-vs-sip.html`, `fd-vs-debt-fund.html`, `old-vs-new-tax-regime.html`, etc.
- **Educational Articles & Category Guides (110):** 104 root-level `.html` articles + 6 `guides/*.html` pages.

---

## 4. Key Configuration & Asset Files

| File | Size | Role |
|---|---:|---|
| `style.css` / `style.src.css` | 39,933 / 50,163 B | Main stylesheet (minified & source) |
| `theme.js` / `theme.src.js` | 22,076 / 26,305 B | Shared UI, nav, search, theme, cookie consent |
| `calculator.js` | 28,829 B | Legacy/unreferenced by HTML pages (`0/155` load it) |
| `search-index.json` | 76,393 B | Client-side search index |
| `sitemap.xml` | 30,461 B | 154 URLs (all with `lastmod: 2026-11-26`) |
| `robots.txt` | 1,116 B | Repo crawler rules (note: live server has Cloudflare Managed block prepended) |
| `ads.txt` | 60 B | `google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0` |
| `vercel.json` | 46,632 B | `cleanUrls: true`, `trailingSlash: false`, 6 headers, 294 redirects |
| `_redirects` | 20,771 B | 293 redirect rules |
| `sw.js` | 324 B | Self-unregistering service worker |
