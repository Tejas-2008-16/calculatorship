# CalculatorShip — URL Structure, Redirects & Indexing Audit (`URL_AND_INDEXING_AUDIT.md`)

**Audit Date:** 27 November 2026  
**Scope:** Canonical conventions, `.html` URL variants (specifically GSC-reported `/budget-planner` vs `/budget-planner.html` and `/step-up.html`), `vercel.json`, `_redirects`, `sitemap.xml`, `search-index.json`, `robots.txt`, `llms*.txt`, and legal/404 indexing directives.

---

## 1. Hostname, HTTPS & Clean URL Conventions

| Convention Check | Verified State Across 155 Files & Configs | Status |
|---|---|---|
| Primary Canonical Host | `https://www.calculatorship.in` (`0` HTTP canonicals, `0` non-`www` canonicals) | Consistent |
| Trailing Slash Policy | `trailingSlash: false` (`vercel.json`); `0` trailing-slash canonicals (`except root /`); `0` trailing-slash internal `<a>` links | Consistent |
| Clean URLs Policy | `cleanUrls: true` (`vercel.json`); `0` internal `<a>` links end in `.html`; `0` `.html` URLs in `sitemap.xml`, `llms.txt`, `llms-full.txt` | Consistent |
| Sitemap Parity (`sitemap.xml`) | **154** URLs = Exact match for `155` HTML files minus `/404` (`0` broken URLs, `0` missing `<lastmod>`) | Consistent |
| Search Index Parity (`search-index.json`) | **153** items (`154` sitemap URLs minus `/sitemap`, `0` broken entries) — **currently blocked from crawl by `robots.txt:14` (`Disallow: /*.json$`)** | Fix `robots.txt:14` |

---

## 2. Investigation of Duplicate `.html` Variants in GSC (`/budget-planner` vs `/budget-planner.html` & `/step-up.html`)

The 26 November 2026 Google Search Console export shows impressions split or lingering on `.html` suffixes:
- `/budget-planner` (`436` imps, `3` clicks, avg pos `8.47`) **AND** `/budget-planner.html` appearing in the Pages report.
- `/step-up.html` (`339` imps, `4` clicks, avg pos `17.27`).

### Forensic Findings Across Source Files & Redirect Configs
1. **Static File Naming vs Vercel Runtime:**
   - Source files on disk are named `budget-planner.html` and `step-up.html`.
   - On **Vercel** (`vercel.json`), `"cleanUrls": true` serves `/budget-planner.html` cleanly at `/budget-planner`, AND explicit `redirects` include `{"source": "/budget-planner.html", "destination": "/budget-planner", "statusCode": 301}`, `{"source": "/step-up.html", "destination": "/step-up", "statusCode": 301}`, plus wildcard `{"source": "/:path*.html", "destination": "/:path*", "statusCode": 301}`.
   - However, **`_redirects`** (used if hosted on Cloudflare Pages / Netlify instead of or alongside Vercel) contains **293** explicit rules vs **294** in `vercel.json` — specifically **missing the wildcard `/:path*.html -> /:path* 301` catch-all**.
2. **Canonical & Self-Referential Signals:**
   - `budget-planner.html` canonical tag declares `https://www.calculatorship.in/budget-planner`.
   - `step-up.html` canonical tag declares `https://www.calculatorship.in/step-up`.
   - Internal `<a href>` scan confirmed **0** links point to `.html` extensions (`sitemap.xml` uses clean `/budget-planner` and `/step-up`).
3. **Likely Cause of `.html` in GSC & Live Verification Needed:**
   - Historical Google indexation prior to `cleanUrls`/301 rollout, **OR** host-level precedence nuance on Vercel where `"cleanUrls": true` interacts with explicit `"/:path*.html"` / `/step-up.html` 301 rules (or apex `calculatorship.in` -> `www.calculatorship.in` multi-hop redirect chain).
   - **Mandatory Phase 6 Verification Protocol:** Run live HTTP `curl -ILs` checks (permitted outside sandbox or verified against live host telemetry with owner) on:
     - `http://calculatorship.in/budget-planner.html`
     - `https://www.calculatorship.in/budget-planner.html`
     - `https://www.calculatorship.in/budget-planner/`
     - `https://www.calculatorship.in/step-up.html`
     - `https://www.calculatorship.in/step-up`
     Confirm every variant resolves in **1 hop (301/308)** cleanly to `https://www.calculatorship.in/<clean-slug>` with zero redirect chains or loops (`200 OK` at clean URL).

---

## 3. `_redirects` vs `vercel.json` Sync & Orphan / Special Page Directives

| Path / Issue | Current State | Proposed Phase 6 Action |
|---|---|---|
| `_redirects` vs `vercel.json` | `vercel.json` has `294` 301 redirects (incl. `/:path*.html -> /:path*`); `_redirects` has `293` (missing wildcard). Wait: check `_redirects` rule list order against all 293 legacy merged paths (`Ctc-vs-in-hand-salary-explained`, `fd-vs-debt-mutual-funds`, etc.) | Keep all **293** existing one-hop 301 redirects intact without breaking single-hop targets; align `_redirects` wildcard/coverage if static host fallback is ever used |
| `robots.txt:14` (`Disallow: /*.json$`) | Disallows search engines from reading `/search-index.json` (`data/rates.json` also blocked if desired, though public) | Add `Allow: /search-index.json` (or remove blanket `/*.json$` if no private JSON exists; `data/` holds public rates) before `Disallow:` rules |
| `llms-full.txt:92` | Prints malformed backticks on `/sitemap.xml\``, `/sitemap\`` | Remove stray backticks so LLM crawlers parse clean canonical URLs |
| `404.html` (`:9, :145`) | Correctly sets `noindex, follow`, **but** includes self-canonical `<link rel="canonical" href="https://www.calculatorship.in/404"/>` AND loads `adsbygoogle.js` (`:7`) | Remove `<link rel="canonical">` and AdSense script from `404.html` so arbitrary 404 responses stay unindexed cleanly |
| Legal / Trust Pages (`about`, `author`, `contact`, `privacy`, `terms`, `disclaimer`, `editorial-policy`, `corrections`, `cookies`) | All carry `index, follow, max-image-preview:large`. Trust/Author/About/Contact/Editorial Policy genuinely merit indexing for brand queries & E-E-A-T (`Tejas Waghmare`, `Calculatorship`), whereas thin boilerplate (`privacy` `291`w, `terms` `265`w, `cookies` `287`w) carry `adsbygoogle.js`. | Keep `about`, `author`, `contact`, `editorial-policy`, `corrections`, `disclaimer`, `privacy`, `terms`, `cookies` indexed for reviewer & user transparency (Part 3.6 & Google transparency norms), strip `adsbygoogle.js` from non-content/error `404` & optionally evaluate boilerplate legal ad suppression with owner |
| Orphan / Under-Linked Pages | `0` strict orphans in `<main>` (except `404.html`); **however**, `nifty-50-index-fund-guide-india` has only `2` `<main>` inbound links and **omitted from `/blog`**, and `7` calculator tools lack cards on `/calculators`. | Add missing cards to `/blog` and `/calculators`, plus contextual cross-links from top hubs & calculators |

---

## 4. Duplicate Topic Cluster & URL Preservation Guarantee

All URL consolidations previously implemented in `vercel.json` / `_redirects` (e.g., `/how-to-start-sip` -> `/how-to-start-your-first-sip-step-by-step`, `/what-is-a-step-up-sip` -> `/step-up-sip-guide`, `/fd-vs-debt-mutual-funds` -> `/fd-vs-mutual-funds-india`, `/Ctc-vs-in-hand-salary-explained` -> `/ctc-vs-in-hand-salary-explained`) are already `301`-redirected and missing from `sitemap.xml` cleanly. **Phase 3–8 MUST NOT rename, delete, or alter any active canonical slug on disk.**
