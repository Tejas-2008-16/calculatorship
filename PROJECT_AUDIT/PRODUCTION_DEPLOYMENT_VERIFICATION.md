# PRODUCTION DEPLOYMENT VERIFICATION — Calculatorship

**Report Date:** 2026-11-29  
**Live Domain:** `https://www.calculatorship.in/`  
**Repository:** `https://github.com/Tejas-2008-16/calculatorship.git`  
**Deployment Status:** **NOT YET DEPLOYED** (`v=8.0` working tree is local only; live production still serves an older `v=6.0` build)

---

## 1. Local Development Server Verification (`http://127.0.0.1:8765/`)

**Test Date:** 2026-11-29  
**Build Tested:** Local uncommitted `v=8.0` working tree on `research-rewrite`  
**Method:** Python `http.server` + Chrome DevTools inspection across `1440x900`, `768x1024`, `390x844`, and `360x800`

| Local Route Tested | HTTP Status | Console Errors | Verified Assets & Behavior |
|---|---:|---:|---|
| `/` (`index.html`) | `200` | `0` | `/fonts/inter.woff2` (`200`), `style.css?v=8.0`, `theme.js?v=8.0`, 0 horizontal overflow on reload |
| `/direct-vs-regular-mutual-funds.html` | `200` | `0` | `/diagrams/direct-vs-regular-ter.svg` (`200`), legible chart |
| `/elss-tax-saving.html` | `200` | `0` | `/diagrams/elss-lockin-timeline.svg` (`200`), legible chart |
| `/income-tax-calculator.html` | `200` | `0` | `/diagrams/income-tax-fy26-27-flow.svg` (`200`), responsive at `390px` & `768px` |
| `/guides/tax-planning.html` | `200` | `0` | Tax Planning hub renders cleanly |

---

## 2. Production Website Verification (`https://www.calculatorship.in/`)

**Test Date:** 2026-11-29 (Phase 10.7 live `curl.exe` verification against current live server)  
**Observed Live Build:** Older `v=6.0` deployment (`style.css?v=6.0`, `theme.js?v=6.0`) behind Cloudflare (`Server: cloudflare`, `x-vercel-cache: HIT`).

| Live Route Tested | Actual Live HTTP Status | Test Date | Notes |
|---|---:|---|---|
| `https://www.calculatorship.in/` | `200` | 2026-11-29 | Serves `v=6.0` build, not `v=8.0` |
| `https://www.calculatorship.in/calculators` | `200` | 2026-11-29 | Accessible |
| `https://www.calculatorship.in/blog` | `200` | 2026-11-29 | Accessible |
| `https://www.calculatorship.in/income-tax-calculator` | `200` | 2026-11-29 | Accessible |
| `https://www.calculatorship.in/80c-deductions-guide` | `200` | 2026-11-29 | Accessible |
| `https://www.calculatorship.in/guides/tax-planning` | **`404`** | 2026-11-29 | Missing on live `v=6.0` build; exists in local `v=8.0` working tree |
| `https://www.calculatorship.in/guides/sip-and-mutual-funds` | **`404`** | 2026-11-29 | Missing on live `v=6.0` build; exists in local `v=8.0` working tree |
| `https://www.calculatorship.in/fonts/inter.woff2` | **`404`** | 2026-11-29 | Missing on live `v=6.0` build; exists in local `v=8.0` working tree |
| `https://www.calculatorship.in/ads.txt` | `200` | 2026-11-29 | Exact 60-byte match (`pub-7598871729388798`) |
| `https://www.calculatorship.in/robots.txt` | `200` | 2026-11-29 | Includes prepended Cloudflare Managed AI-bot block |
| `https://www.calculatorship.in/sitemap.xml` | `200` | 2026-11-29 | Accessible |
| `https://www.calculatorship.in/about` | `200` | 2026-11-29 | Accessible |
| `https://www.calculatorship.in/contact` | `200` | 2026-11-29 | Accessible |
| `https://www.calculatorship.in/privacy` | `200` | 2026-11-29 | Accessible |
| `https://www.calculatorship.in/disclaimer` | `200` | 2026-11-29 | Accessible |
| `http://calculatorship.in/` | `308` → `308` | 2026-11-29 | 2-hop redirect (`http://` → `https://calculatorship.in/` → `https://www.calculatorship.in/`) |

---

## 3. Expected Production Routes (Post-Deployment — `NOT VERIFIED`)

Because the `v=8.0` working tree has **not** yet been committed or deployed, all post-deployment checks on the new routes are **`NOT VERIFIED`**:

| Expected Production Route | Expected HTTP Status | Post-Deploy Verification Status |
|---|---|---|
| `https://www.calculatorship.in/` (with `style.css?v=8.0` & `theme.js?v=8.0`) | `200` | `NOT VERIFIED` (Pending Deployment) |
| `https://www.calculatorship.in/guides/tax-planning` | `200` | `NOT VERIFIED` (Currently `404`) |
| `https://www.calculatorship.in/guides/sip-and-mutual-funds` | `200` | `NOT VERIFIED` (Currently `404`) |
| `https://www.calculatorship.in/guides/fd-and-fixed-income` | `200` | `NOT VERIFIED` |
| `https://www.calculatorship.in/guides/gold-and-sgb` | `200` | `NOT VERIFIED` |
| `https://www.calculatorship.in/guides/loans-and-emi` | `200` | `NOT VERIFIED` |
| `https://www.calculatorship.in/guides/budgeting-and-salary` | `200` | `NOT VERIFIED` |
| `https://www.calculatorship.in/fonts/inter.woff2`, `inter-regular.woff2`, `inter-semibold.woff2` | `200` | `NOT VERIFIED` (Currently `404`) |
| `https://www.calculatorship.in/diagrams/sip-compounding-flow.svg` (+ 5 other `/diagrams/*.svg`) | `200` | `NOT VERIFIED` (New in Phase F) |

---

## 4. Vercel Deployment Configuration

- **Config File:** [vercel.json](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/vercel.json) (valid JSON)
  - `cleanUrls: true`, `trailingSlash: false`
  - `headers`: 6 rules (HSTS, COOP, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, updated `Content-Security-Policy-Report-Only`, 1-year `immutable` static caching)
  - `redirects`: 294 `301` redirect rules (covering all 41/50 deleted/consolidated HTML pages)
- **Ignore / Build Files:** `.vercelignore` (`False` — does not exist), `package.json` (`False` — pure static deployment), `.github/` (`False` — no GitHub Actions workflows).
- **Asset Paths:** `guides/*.html` (6 files), `fonts/*.woff2` (3 files), and `diagrams/*.svg` (6 files) are all present on disk and not excluded.

---

## 5. Remaining Deployment Blockers

1. **Uncommitted Working Tree (Critical):** `git`, `gh`, and `vercel` CLIs are not installed in this environment. All audited changes (`v=8.0` assets, `guides/`, `fonts/`, `diagrams/`, HTML/SEO/content fixes) remain uncommitted on `research-rewrite`.
2. **Production Branch Drift (Critical):** Live `calculatorship.in` serves an older `v=6.0` build until the owner commits, merges into `main`, and deploys to Vercel.
3. **Cloudflare Dashboard Items (Medium):** Cloudflare Managed `robots.txt` prepends AI-training bot disallows (`GPTBot`, `ClaudeBot`, `Google-Extended`, etc.), and `http://calculatorship.in/` takes 2 `308` hops to reach `https://www.calculatorship.in/`.

---

## 6. Exact Owner Verification Steps After Deployment

After committing, merging to `main`, and deploying to Vercel, run the following checks:

### A. PowerShell / `curl.exe` Route Check
```powershell
$routes = @(
  "/", "/guides/tax-planning", "/guides/sip-and-mutual-funds",
  "/guides/fd-and-fixed-income", "/guides/gold-and-sgb",
  "/guides/loans-and-emi", "/guides/budgeting-and-salary",
  "/fonts/inter.woff2", "/fonts/inter-regular.woff2", "/fonts/inter-semibold.woff2",
  "/diagrams/sip-compounding-flow.svg", "/diagrams/direct-vs-regular-ter.svg",
  "/diagrams/elss-lockin-timeline.svg", "/diagrams/emi-amortization-split.svg",
  "/diagrams/income-tax-fy26-27-flow.svg", "/diagrams/budget-50-30-20.svg",
  "/ads.txt", "/sitemap.xml", "/robots.txt"
)
foreach ($r in $routes) {
  $code = curl.exe -s -o NUL -w "%{http_code}" "https://www.calculatorship.in$r"
  Write-Output "$code <- https://www.calculatorship.in$r"
}
```
Expected: Every route above returns **`200`**.

### B. Browser & DevTools Verification
1. Open `https://www.calculatorship.in/` in Chrome Incognito → open **DevTools → Network** → confirm `/fonts/inter.woff2` and `/style.css?v=8.0` return `200` with `0` Console errors.
2. Open `/direct-vs-regular-mutual-funds`, `/elss-tax-saving`, `/income-tax-calculator`, and `/guides/tax-planning` → confirm the SVG diagrams and hub cards render cleanly on desktop and mobile (`360px` / `390px`).
3. Run **PageSpeed Insights** (`https://pagespeed.web.dev/`) on `/` and `/income-tax-calculator` to record real live Core Web Vitals.
