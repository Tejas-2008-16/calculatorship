# CalculatorShip — Full Technical Website Audit (`WEBSITE_AUDIT.md`)

**Audit Date:** 27 November 2026  
**Target Codebase:** `c:\Users\ravin\OneDrive\Desktop\50 websites\calculatorship` (`https://www.calculatorship.in/`)  
**Phase Status:** Phase 2 (Read-Only Diagnostic — zero production files modified)  
**Baseline Safety Check:** External backup verified outside deployable tree (`calculatorship-backup-20261126-145824-phase0`); reference unit suite (`node tests/calculators.test.js`) passes **29/29** tests on existing formulas.

---

## 1. Executive Summary & Prior-Draft Refutation Register

Before beginning Phase 3 implementation, it is critical to retire stale assumptions left by earlier `26 Nov 2026` draft audit notes that described an older pre-`v7.0` build. Every count below was re-measured directly against the `155` HTML files and compiled assets currently on disk:

| Metric / Claim | Earlier Draft Audit Assumption | Live Codebase Reality (27 Nov 2026) | Impact Triage |
|---|---|---|---|
| HTML file count | 149 HTML files | **155 HTML files** (149 root + 6 `guides/*.html`), containing **31** true calculator pages with live math controls (`26` dedicated + `5` embedded guide calculators) + `1` form page (`contact.html`) | **Real Impact** |
| Meta descriptions & titles | 49 missing meta descriptions | **0** missing meta descriptions, **0** duplicate titles, **0** duplicate meta descriptions across all 155 files | Baseline Fixed (maintain) |
| Language attribute (`lang`) | Missing `en-IN` | **0** files missing `<html lang="en-IN">` | Baseline Fixed (maintain) |
| Cloned `80c-deductions-guide` JSON-LD | 28 affected files | **6** remaining files (`fd-vs-mutual-funds-india.html`, `how-to-start-your-first-sip-step-by-step.html`, `mutual-fund-categories-guide.html`, `nifty-50-index-fund-guide-india.html`, `sovereign-gold-bond-sgb-guide-india.html`, `what-happens-if-you-miss-sip-payment.html`) | **Real Impact** |
| Legal page robots directives | `noindex` on Privacy/Terms/Disclaimer | All legal/trust pages already carry `index, follow, max-image-preview:large` (`only 404.html` carries `noindex, follow`) | Verify policy alignment |
| External Google Fonts (`Lexend`) | Loaded externally | Removed; self-hosted `/fonts/inter*.woff2` used (though byte-identical font files + preload mismatch create redundant network fetch) | **Real Impact (Perf)** |
| AdSense & GA4 integration | Missing or commented out | All **155** `<head>` blocks load `ca-pub-7598871729388798` + `adsbygoogle.js` (**even `404.html` & legal pages**); inline `gtag('config','G-0C93Q0VBQP')` executes before cookie consent; **17** files duplicate GA4 (`4` script occurrences) | **Real Impact** |

---

## 2. Technology Stack & Architecture Inventory

| Layer | Implementation on Disk | Notes / Findings |
|---|---|---|
| Markup | **155** static HTML5 documents (`149` root + `6` `guides/*.html`) | Zero bundler; scripts in `scripts/` generated prior HTML mutations |
| Stylesheets | `style.src.css` (`39,692 B`, `1,475` lines) compiled to `style.css` (`31,510 B`) + inline `<style id="critical-css">` in each HTML `<head>` | Async CSS load via `media="print" onload="this.media='all'"` + `<noscript>`; `25` CSS vars missing from `#critical-css` (`18` vs `43` in `style.src.css`) |
| Shared JS | `theme.src.js` (`16,765 B`, `416` lines) compiled to `theme.js` (`14,557 B`), loaded with `defer` on all 155 pages | Handles consent script loader, dark/light toggle + logo swap, nav dropdowns/drawer, `--range-pct` slider fill, INR preset chips, search modal (`/`), scroll progress bar, `.table-wrapper` injection, result copy CTA, directory filter |
| Legacy / Unused JS & Ad Scripts | `calculator.js` (`28,829 B`), `advertising/config.js` (`679 B`), `advertising/register.js` (`5,332 B`), `advertising/client-service-worker.js` (`156 B`) | **0 HTML references** (`0` pages import `calculator.js` or `advertising/*`); `sw.js` (`324 B`) is a clean self-unregistering cleanup worker |
| Static Data & Search | `data/rates.json` (`3,178 B`), `data/site-graph.json` (`6,046 B`), `search-index.json` (`76,393 B`, `153` items) | `data/rates.json` still lists `12%` & `28%` GST slabs; `robots.txt:14` disallows `/*.json$`, blocking `/search-index.json` |
| Hosting / Routing | `vercel.json` (`294` 301 rules, `cleanUrls: true`, `trailingSlash: false`) + `_redirects` (`293` 301 rules) | Exact diff: `vercel.json` includes wildcard `(/:path*.html -> /:path*, 301)`; `_redirects` omits wildcard |
| Calculator Engines | Inline `<script>` per page across **31** true calculators | `26` dedicated tool pages + `5` embedded calculators inside guide pages; only `12` formulas covered in `tests/calculators.test.js` |

---

## 3. Detailed Technical & DOM Defect Audit (Impact Triage)

### 3.1 Critical & High-Impact Functional / DOM Bugs (Fix in Phases 3–6)

1. **`contact.html` Broken Form & Conflicting Inline Scripts (`contact.html:151–296`):**
   - `<form action="" id="contact-form" method="POST">` intercepts submit (`:259–270`) and displays an ungrounded `"Thank you! Your feedback message has been logged in your browser session. (Note for site owner: connect a Formspree or Web3Forms endpoint in contact.html...)"` while resetting the form (`form.reset()`) and **sending nothing anywhere**.
   - Below that, an orphaned second `<script>` (`:272–296`) defines `window.csComposeEmail`, which is never attached to any button/submit handler AND queries non-existent `document.getElementById('user-email')` (`contact.html` only has `#name`, `#topic`, `#message`).
   - Node VM multi-script extraction fails on `contact.html` (`SyntaxError: evalmachine.<anonymous>:2`).
2. **`50000-salary-how-much-save-invest-spend.html` Raw ChatGPT DOM & Prompt Artifacts (`:251–359`):**
   - Contains raw ChatGPT editor markup (`class="PDq2pG_selectionAnchorContainer"`, `class="group TyagGW_tableContainer"`, `class="TyagGW_tableWrapper flex flex-col-reverse w-fit"`, `data-start`, `data-end`, `data-section-id`, `class="w-fit min-w-(--thread-content-width)"`).
   - Renders literal LLM prompt instructions directly to visitors: `"Create a Table block:"` (`:281`), `"Then add this important note:"` (`:283`), `"You can make this section interactive by linking: CTA → Emergency Fund Calculator"` (`:327`), `"[Use SIP Calculator →]"` (`:333`), `"This would make the article much more useful."` (`:335`).
   - Prematurely closes `.article-page` before line `252`, dropping main body prose into full-width outside the article grid (`:251`).
3. **`404.html` Broken CSS Syntax & Misplaced Scripts (`404.html:6–7, 56–60, 145`):**
   - Line `56` contains malformed CSS: `background: linear-gradient(135deg, var(--accent);` (unclosed parenthesis + missing `linear-gradient` second stop / `-webkit-background-clip`).
   - Embeds `ca-pub-7598871729388798` + async `adsbygoogle.js` (`:6–7`) on a `noindex, follow` 404 error page.
   - Emits `<link href="https://www.calculatorship.in/404" rel="canonical"/>` (`:145`) even when rendered dynamically as HTTP 404 response for nonexistent URLs.
4. **Calculator SSR vs Client JS Discrepancies (`14` pages) & Mathematical Formula Drift:**
   - Static HTML pre-rendered totals (`#res-*`) contradict live JS outputs on page load on **14** calculator pages; **6** have material inaccuracies (>₹1,000 or broken logic):
     - `epf-calculator.html` (`:286–298, 635`): SSR `₹1,46,42,000` (`₹11.70L` empr) vs live JS `₹2,36,20,865` (`₹33.77L` empr) — AND JS line `:635` uses `(currBalance + yearDeposit / 2) * rate` instead of EPFO monthly running-balance interest (`₹2,36,93,504`).
     - `swp-calculator.html` (`:359, 449–451`): SSR & worked example print `₹1,82,35,841` (`Yr 1: ₹1,01,95,595`) vs exact JS/Python formula **`₹2,00,18,303`** (`Yr 1: ₹1,01,87,614`).
     - `emi-calculator.html` (`:323–327, 419`): SSR & worked example print `₹12,48,220` saved / `₹91,65,659` payable / `15.4 yrs` vs exact JS/Python **`₹13,89,250`** / **`₹90,24,629`** / `187` mos (`15.58 yrs`).
     - `income-tax-calculator.html` (`:315–323, 415–425`): SSR displays stale FY24-25 tax numbers (`₹1,32,600` / `₹1,37,800` / `saves ₹5,200`) while JS & worked example below it show FY 2026-27 (`₹97,500` / `₹1,40,400` / `saves ₹42,900`).
     - `in-hand-salary-calculator.html` (`:277–293`): Stale SSR `₹76,450`/mo (`₹55,000` tax) vs live JS `₹80,904`/mo (`₹0` u/s 87A).
     - `step-up.html` (`:283, 358, 362, 450, 455, 519`): SSR & worked example state `₹33,84,888` vs live JS `₹33,74,326` (diff `₹10,562`), hero says `₹1.99 Crore` vs FAQ `₹2.03 Crore`, typo `"crorepatit"` (`:466`), and lacks requested inflation-adjusted toggle.
   - Minor SSR/placeholder diffs (`8` pages): `cumulative-fd-calculator` (`--` placeholder), `sgb-calculator` (`--` at `:353`, `10.34%` SSR vs `9.95%` text at `:387`), `goal`, `repo-rate-hike-home-loan-emi-impact-india` (`21` vs `27 months`), `epf-withdrawal-rules-25-percent-minimum-balance`, `nps-calculator`, `recurring-deposit-rd-calculator-guide-india`, `salary-hike-calculator` (`₹98,570` text at `:605` vs `₹98,571` JS), `stock-average-calculator-guide-india`, `us-stocks-india-tax-schedule-fa-guide`.
5. **Unbounded Numeric Calculator Inputs (`14` pages) & Missing US/EN-IN Consistency (`index.html`):**
   - `14` interactive calculators (`8th-pay-commission`, `budget-planner`, `cagr-calculator`, `cagr-vs-xirr`, `compound-interest-calculator`, `gst-calculator`, `in-hand-salary-calculator`, `inflation-calculator`, `nps-calculator`, `recurring-deposit`, `repo-rate-hike`, `salary-hike-calculator`, `simple-interest-calculator`, `us-stocks` out of `31` interactive tools) omit JS min/max input clamping (`clamp=False`), allowing negative, zero, or out-of-range manual entry without inline feedback.
   - `index.html:374–438` hardcodes US comma formatting (`₹120,000`, `₹1,615,266`) in SSR schedule rows instead of Indian grouping (`₹1,20,000`, `₹16,15,266`).
6. **DOM Closure & Content Placement Errors (`40` elements outside `</main>`, `5` missing `#main-content`):**
   - `5` pages lack `id="main-content"` (`corrections.html`, `disclaimer.html`, `editorial-policy.html`, `rbi-floating-rate-savings-bonds-guide.html`, `treasury-bills-india-guide.html`), breaking `.skip-link` target and `main#main-content` layout container (`style.src.css:528`).
   - `5` guides close `.article-page` prematurely (`50000-salary`, `elss-tax-saving`, `health-insurance-80d-tax-deduction-guide`, `how-gold-price-is-decided-in-india-guide`, `mutual-fund-taxation-india-complete-guide`), leaving sections/takeaways unstyled below the grid.
   - `40` elements sit outside `</main>` — including **`15` duplicate `.official-sources`** sections rendered between `</main>` and `<footer>` (e.g., `budget-planner`, `epf-calculator`, `lumpsum`, `step-up`, `cagr-calculator`, `compound-interest-calculator`, `goal`, `gratuity-calculator`, `gst-calculator`, `hra-calculator`, `in-hand-salary-calculator`, `inflation-calculator`, `life-insurance-tax-deduction`, `nps-calculator`, `simple-interest-calculator`) plus stray footer/FAQ/script blocks in `rbi-floating-rate-savings-bonds-guide.html`, `treasury-bills-india-guide.html`, `sip-pause-vs-stop-mutual-fund.html`, `inflation-impact-on-savings-india.html`.
   - `26` files render unclosed/malformed HTML comments as literal visible text (`naked_comments`, e.g. `================= FOOTER ================= COOKIE BANNER...`).
   - `17` guide pages use `id="readProgress"` instead of `id="reading-progress"` expected by `theme.src.js:279`, leaving the reading progress bar non-functional.
7. **Consent Logic & Duplicate Analytics / Residual Ad Slots:**
   - Inline `<script>gtag('config', 'G-0C93Q0VBQP');</script>` executes immediately in every `<head>` (`index.html:12–17`) while only the external `gtag/js` script waits for consent (`theme.src.js:6`), queueing hits in `window.dataLayer` before user choice AND **17** files duplicate GA4 (`4` script tags; `task-1764.log:191`).
   - `salary-hike-calculator.html:456–679` retains **`3` hidden `<ins class="adsbygoogle">` slots** (`display: none !important`), while all `155` `<head>` blocks load `adsbygoogle.js` including `404.html` and thin legal pages.
8. **Defined vs Undefined CSS Custom Properties & Contrast Breakage:**
   - `13` undefined CSS variables (`--border`, `--slate-soft`, `--link-color`, `--emerald-bright`, `--brand`, `--gold`, etc.) across HTML pages silently fall back to browser defaults (`task-1764.log:173–186`).
   - `fd-calculator.html:282` `.math-formula` renders white `#FFFFFF` text on pale `#F3F6FA` background inside `.calc-hero` (`style.src.css:536` vs `:1034`).
   - `85` files inline hardcoded light backgrounds (`#FAFBF9`, `#f0fdf4`, `#ECF7F2`) and `111` files hardcode light-mode foreground hexes (`#78350f`, `#166534`, `#dc2626`) that break dark-mode legibility (`about.html:143`, `contact.html:143`, `author.html:161`).

### 3.2 Optional / Low-Impact Polish (Address Opportunistically in Phase 5)

| Item | Occurrence | Why Lower Priority |
|---|---|---|
| Empty `<noscript></noscript>` tags | `138` HTML files (`index.html:38`, `404.html:38`) | Harmless validator noise; clean during shared `<head>` normalization |
| Relative `href="favicon.svg"` vs root-relative `/favicon.svg` | `40` root HTML files (`index.html:37`) | Works at root `/slug`, breaks if nested under `/guides/` — normalize to `/favicon.svg` |
| `&amp;` inside `<h1>` markup | `84` HTML files | Valid HTML entity escaping; keep clean HTML entities in DOM while fixing `&amp;` inside JSON-LD (`5` files) |
| Missing `@media (prefers-reduced-motion: reduce)` & `::-moz-range-progress` | `style.src.css` | Accessibility & Firefox visual refinement; add in Phase 3 global stylesheet |
| Unused legacy scripts/images (`calculator.js`, `advertising/*`, `og-image.png`, `logo.svg`, `logo-footer.svg`) | Repo root & `advertising/` | Zero runtime request cost today; archive/document cleanly after confirming rollback path |

---

## 4. Triage Matrix for Phase 3–7 Execution

| Priority | Action Bucket | Target Phase |
|---|---|---|
| **P0** | Fix `contact.html` broken submit + `404.html:56` CSS + `50000-salary` ChatGPT DOM + GA4 consent/duplication + `robots.txt:14` & `llms-full.txt` backticks | Phases 3, 5, 6 |
| **P0** | Fix EPF, SWP, EMI, Income Tax, In-Hand Salary, Step-Up SIP math/SSR mismatches + add input clamping across all 31 calculators | Phases 4, 7 |
| **P1** | Clean `6` cloned `80c` JSON-LD blocks, `26` naked comments, `40` out-of-main elements, `15` dup source sections, `17` `#readProgress` IDs, `5` missing `#main-content`, `29` heading skips | Phases 5, 6 |
| **P1** | Replace `#critical-css` missing vars, fix `fd-calculator:282` + `13` undefined vars + `85/111` dark-mode inline hexes + single-font WOFF2 delivery | Phase 3 |
| **P2** | Add missing cards on `/calculators` (`7` tools) & `/blog` (`nifty-50`, `what-happens`), replace middots in `guides/*.html`, add `@media print` / reduced motion | Phases 3, 5, 6 |
