# CalculatorShip — Technical & On-Page SEO Audit (`SEO_AUDIT.md`)

**Audit Date:** 27 November 2026  
**Scope:** All **155** HTML files on disk (`149` root + `6` `guides/*.html`), `sitemap.xml`, `robots.txt`, `vercel.json`, `_redirects`, `llms.txt`, `llms-full.txt`, and `search-index.json`.

---

## 1. Indexability, Crawl Controls & Metadata Baseline

| SEO Check | Audit Result (Verified Across 155 Files) | Status |
|---|---|---|
| `<title>` uniqueness & presence | **155/155** unique titles (`0` missing, `0` duplicates) | Pass (CTR refinements in `GSC_PAGE_ACTION_PLAN.md`) |
| `<meta name="description">` uniqueness | **155/155** unique descriptions (`0` missing, `0` duplicates) | Pass (CTR refinements in `GSC_PAGE_ACTION_PLAN.md`) |
| `<h1>` count per page | **155/155** have `<h1>` count = `1` | Pass |
| Heading hierarchy (`h1->h2->h3`) | **29** pages skip heading levels: `50000-salary` (`h1->h3`), `section-80ddb` (`h1->h3`), and **27** guides jumping `h2->h4` | **Defect — Fix in Phase 5/6** |
| Canonical tags (`rel="canonical"`) | **155/155** self-referencing `https://www.calculatorship.in/...`, `0` HTTP, `0` non-www, `0` trailing slash; (`404.html:145` sets `/404`) | Remove canonical from `404.html`; verify live redirects |
| Robots `<meta>` directives | Only `404.html:9` carries `noindex, follow`; all other **154** pages (including legal/trust pages) carry `index, follow, max-image-preview:large` | Review legal `index` strategy + `404` header |
| Open Graph & Twitter tags | Present across site; **6** files contain duplicate `<meta name="twitter:title">` (`fd-vs-mutual-funds-india`, `how-to-start-your-first-sip-step-by-step`, `mutual-fund-categories-guide`, `nifty-50-index-fund-guide-india:39,143`, `sovereign-gold-bond-sgb-guide-india`, `what-happens-if-you-miss-sip-payment:40`) | **Defect — Deduplicate in Phase 6** |
| Image `alt` & broken images | `311` `<img>` tags (`310` SVG brand marks + `1` non-logo `og-image.webp` in `stock-average-calculator-guide-india`), **0** missing `alt` | Pass (add article visuals only where informative) |
| Broken internal links / extensions | **0** broken internal links, **0** `.html` internal `<a>` hrefs, **0** trailing-slash internal `<a>` hrefs across static HTML | Pass (keep link check in Phase 7 CI) |

---

## 2. Structured Data (JSON-LD) Bugs (High Priority)

Direct deep validation of `<script type="application/ld+json">` blocks surfaced **four** systemic schema integrity defects (even though JSON syntax parses with `0` JSON errors):

1. **Cloned `80c-deductions-guide` JSON-LD on `6` Unrelated Finance Guides:**
   Each of the 6 files below retains a complete, stale `@graph` declaring `"headline": "Section 80C Tax Deductions in India: Eligible Options & Limits"`, `"mainEntityOfPage": "https://www.calculatorship.in/80c-deductions-guide"`, and a stale `"BreadcrumbList"` pointing to `/80c-deductions-guide` — stacked directly above a second JSON-LD block for the real page:
   - `fd-vs-mutual-funds-india.html`
   - `how-to-start-your-first-sip-step-by-step.html`
   - `mutual-fund-categories-guide.html`
   - `nifty-50-index-fund-guide-india.html` (`:49–142`, ahead of `:145–209` — a priority GSC page)
   - `sovereign-gold-bond-sgb-guide-india.html`
   - `what-happens-if-you-miss-sip-payment.html` (`:50–142`, ahead of `:145–209` — a priority GSC page)
2. **Duplicate `FAQPage` Schema Objects (`7` Pages):**
   Because of the stacked graphs above (plus a double block on `sip-pause-vs-stop-mutual-fund.html`), **7** pages output **2** `FAQPage` entities per document, violating Google Search Central's one-`FAQPage`-per-page rule. Note also current Google eligibility: rich FAQ results are limited primarily to authoritative government/health sites, so valid `FAQPage` markup must match visible `<details class="faq-item">` answers verbatim without spam or duplication.
3. **Visible HTML-Escaped `&amp;` Inside JSON-LD (`5` Pages):**
   Five files (`fd-vs-mutual-funds-india`, `mutual-fund-categories-guide`, `nifty-50-index-fund-guide-india:150,195`, `sovereign-gold-bond-sgb-guide-india`, `what-happens-if-you-miss-sip-payment:150,194`) output literal `"&amp;"` inside `"headline"` and `"BreadcrumbList"` `"name"` strings instead of plain `"&"`.
4. **Merged Single-Question `<details>` / Missing Visible Parity (`20` Pages, `21` Entries):**
   In `20` pages (`50-30-20-rule-india`, `cagr-calculator`, `epf-calculator`, `gratuity-calculator`, `gst-calculator`, `hra-calculator`, `in-hand-salary-calculator`, `inflation-calculator`, `nps-calculator`, `simple-interest-calculator`, `sip-pause-vs-stop-mutual-fund` [twice], `tax-loss-harvesting-india`, etc.), FAQ markup merges or misaligns question counts relative to visible `<details>` items, and `sip-pause-vs-stop-mutual-fund` places visible FAQ items outside `</main>` (`:3594`).
5. **Organization vs Person & Verification:**
   `index.html:49–61` emits `"Organization"` `"name": "Calculatorship"` with `logo-light.svg` and truthful `knowsAbout` topics (`author`: `Tejas Waghmare`). Preserve truthful attribution — do NOT add fabricated `AggregateRating`, `Review`, awards, or credentials schema.

---

## 3. Site Architecture, Internal Linking & Content Depth Gaps

### 3.1 Priority Hub Omissions (High-Impact Findability Loss)
- **`blog.html` omits `2` of our active GSC priority guides:** `/nifty-50-index-fund-guide-india` (`1,015` impressions, `0` clicks) and `/what-happens-if-you-miss-sip-payment` (`333` impressions, `0` clicks) are missing from the `133` article cards rendered inside `blog.html`.
- **`calculators.html` (`24` tool cards + `6` topic hubs) omits `7` active interactive calculators** as grid cards (`8th-pay-commission-salary-calculator-fitment-factor`, `cagr-vs-xirr-vs-absolute-return-guide-india`, `epf-withdrawal-rules-25-percent-minimum-balance`, `hra-exemption-rent-paid-to-parents-india`, `inflation-calculator` [only inline text link], `repo-rate-hike-home-loan-emi-impact-india`, `us-stocks-india-tax-schedule-fa-guide`).
- **Low Internal Authority on High-Impression GSC Guides:**
  - `/nifty-50-index-fund-guide-india`: only **`2`** inbound `<main>` links across the entire 155-page site (`/guides/sip-and-mutual-funds`, `/sitemap`).
  - `/how-gold-price-is-decided-in-india-guide`: only **`4`** inbound `<main>` links (`/blog`, `/gold-vs-mutual-funds`, `/guides/gold-and-sgb`, `/sitemap`), vs `34–36` inbound links on calculators.

### 3.2 Thin Content, Topic Hubs & Content Quality Issues (`< 800` Words in `<main>`)
Excluding `404.html` (`76`w) and legal/utility pages (`265–609`w), key content/hub pages under 800 `<main>` words are:
- **`guides/gold-and-sgb.html` (`208`w)** and **`guides/loans-and-emi.html` (`275`w)**: Very light link hubs lacking introductory decision frameworks, rate tables, or calculator cross-guides (contrast `guides/sip-and-mutual-funds.html` at `1,205`w and `guides/tax-planning.html` at `1,126`w).
- **`guides/budgeting-and-salary.html` (`616`w)** and **`guides/fd-and-fixed-income.html` (`705`w)**: Can be strengthened with clear comparison summaries and statutory quick references without keyword stuffing.
- **`what-happens-if-you-miss-sip-payment.html` (`791`w)** and **`nifty-50-index-fund-guide-india.html` (`888`w)**: High GSC impression pages (`333` and `1,015` impressions) that lack depth on NACH recovery flows / BSE Star MF & AMC pause rules and TRI tracking error comparison tables respectively.
- **`50000-salary-how-much-save-invest-spend.html`**: Embarrassing raw ChatGPT prompt instructions (`"Create a Table block:"`) and DOM wrappers damage site-wide perceived quality.
- **Keyword-stuffed headings & AI phrasing:** `lumpsum.html:412` (`<h2>Taxes impact net returns. Patience creates substantial wealth...</h2>`), `"Step / Phase / Stage"` scaffolding across `9` files, and capitalized `"Fixed"` search-replace errors across `>= 23` files.

### 3.3 Citation Specificity (`277` Homepage-Only External Links)
Across `112` files, `277` official citations point strictly to generic root domains (`https://incometaxindia.gov.in`, `https://www.rbi.org.in`, `https://www.amfiindia.com`, `https://www.sebi.gov.in`) instead of verified deep circular, FAQ, or statutory Act subpages where available.

---

## 4. `robots.txt`, Sitemap & AI Search Engine (GEO) Crawl Readiness

1. **`robots.txt` already permits Googlebot, AdSense, Bingbot, and 13 AI crawlers (`:19–69`) plus `/sitemap.xml` (`:6, 72`)** — answering earlier AI-crawling questions positively.
2. **Blocking Bug at `robots.txt:14`:** `Disallow: /*.json$` blocks search engines from fetching `/search-index.json` (`76,393 B`), even though site search uses it and public JSON is not sensitive. Either allow `/search-index.json` explicitly above line 14 or leave internal admin paths excluded only.
3. **`llms-full.txt` Backtick Typo (`llms-full.txt:92`):** Renders trailing Markdown backticks on URL strings (`/sitemap.xml\``, `/sitemap\``), breaking automated parser extraction (`task-1964.log:626`). `llms.txt` (`48` URLs) parses cleanly with zero errors.
4. **`sitemap.xml` Parity:** `154` URLs match disk `155 - {404.html}` (`100%` clean, `0` `.html` suffixes, `0` missing `<lastmod>`). Cross-linking GSC priority guides properly across `/blog`, `/`, and Topic Hubs ensures discovery alignment.
