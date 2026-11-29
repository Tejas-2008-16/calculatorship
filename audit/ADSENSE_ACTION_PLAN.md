# CalculatorShip — Google AdSense Remediation & Action Plan (`ADSENSE_ACTION_PLAN.md`)

**Plan Date:** 27 November 2026  
**Publisher Profile:** `ca-pub-7598871729388798` (`ads.txt` valid at root `https://www.calculatorship.in/ads.txt`)  
**Policy Principle:** No code change can force or guarantee Google AdSense approval. This roadmap strictly resolves verifiable technical bugs, policy friction, and content-quality gaps in controlled sequence (Phases 3–7). All existing tracking/verification snippets (`ca-pub-7598871729388798`, GSC meta, `G-0C93Q0VBQP`) must be preserved cleanly with consent compliance.

---

## 1. Clear Separation of Responsibility (4 Categories)

### Category A: Actual Technical Problems (Pure Engineering Bugs)
| Issue | Exact Location | Planned Fix (Phase) |
|---|---|---|
| Broken contact form submission & dead `csComposeEmail` script (`#user-email` missing, fake browser log note, multi-script parse error) | `contact.html:151–296` | Replace with working verified direct email (`tejascopywrites@gmail.com`) + honest `mailto:` builder explicitly labeled as opening the visitor's email client (**Phase 5**). |
| Missing `id="main-content"` landmark (`5` pages) & `40` DOM blocks outside `</main>` (`15` duplicate source sections) + premature `.article-page` closure (`5` guides) | `disclaimer`, `editorial-policy`, `corrections`, `rbi-floating-rate`, `treasury-bills`, `how-gold-price:362`, `50000-salary:251`, etc. | Repair HTML document landmarks, contain all sections inside `<main id="main-content">`, and eliminate duplicated source blocks (**Phase 5/6**). |
| Critical calculator SSR-vs-JS & formula contradictions (`epf`, `swp`, `emi`, `income-tax`, `in-hand-salary`, `step-up`) + `14` tools lacking min/max clamping | Inline HTML `<span id="res-*">` & calculator scripts across `14+` pages | Synchronize static pre-rendered numbers with corrected JS calculations, fix EPFO monthly balance loop, add input clamping & `tests/calculators.test.js` coverage across all 31 calculators (**Phase 4**). |
| Double-fetched identical `48,256 B` `.woff2` font files + `9` missing preloads + `25` missing `#critical-css` vars | `style.src.css:7–23`, all `<head>` blocks | Unify `@font-face` + single `/fonts/inter.woff2` preload across all 155 pages; sync `#critical-css` (**Phase 3/6**). |
| `fd-calculator:282` illegible `.math-formula` (`#FFF` on `#F3F6FA`), `10` inline dark-hero `h1`, `13` undefined CSS vars, `85/111` dark-mode-breaking inline hexes | `fd-calculator.html:282`, `style.src.css`, `about/contact/author` | Migrate 100% of surfaces/alerts to `calculatorship-design-system` tokens (**Phase 3 & 5**). |
| `404.html:56` unclosed `linear-gradient(` CSS rule & stray `/404` canonical (`:145`) | `404.html:56,145` | Clean `404.html` layout using shared styles and remove self-canonical tag (**Phase 5/6**). |
| `17` broken `#readProgress` IDs, `26` visible naked HTML comment nodes, `6` cloned `80c` JSON-LD schemas, `17` duplicate `4x` GA4 scripts, `robots.txt:14` blocking `/search-index.json`, `llms-full.txt:92` backticks | Multiple HTML files + `robots.txt` + `llms-full.txt` | Clean across shared sync & page passes (**Phase 5/6**). |

### Category B: Content-Quality Concerns (Primary Root Causes of *"Low Value Content"*)
| Issue | Exact Scope | Planned Remediation (Phases 4–6) |
|---|---|---|
| Raw ChatGPT DOM & literal prompt directives visible in article | `50000-salary-how-much-save-invest-spend.html:262–354` | Rewrite body cleanly in grounded Indian personal-finance prose at same canonical URL (`humanizer` + `calculatorship-design-system` quality). |
| Keyword-stuffed `<h2>` spam & `"Step/Phase/Stage"` LLM scaffolding | `lumpsum.html:412`, `9` files (`Step 1 / Phase 2 / Stage 3`) | Rewrite into concise, natural headings and step instructions (**Phase 4/5**). |
| Mid-sentence capitalization bug (`"Fixed"`) & typos (`"crorepatit"`) | `>= 23` HTML files + `step-up.html:466`, `emi-calculator.html:444,450`, `fd-calculator.html:393`, `swp-calculator.html:469` | Clean all corrupted phrases manually/safely without breaking genuine nouns (*Fixed Deposit*) (**Phase 5**). |
| Duplicate date strips (`9` pages) & thin hub/GSC articles | `how-gold-price:260–279`, `what-happens-if-you-miss-sip-payment` (`791`w), `nifty-50` (`888`w), `guides/gold-and-sgb` (`208`w), `guides/loans-and-emi` (`275`w) | Enforce strictly **one** genuine `.article-byline`, enrich thin guides & hubs with worked tables, checklists, and decision comparisons (**Phase 5/6**). |
| Statutory rate inconsistencies (`Sec 194A ₹40k vs ₹50k`, `GST 12%/28%`, `LRS ₹7L vs ₹10L`, `MSSC`) | Tracked in **9-item Verification Register** (`FINANCIAL_CONTENT_REVIEW.md`) | Verify each item against official `RBI`/`CBDT`/`CBIC`/`India Post` portals (or annotate verified dates/caveats transparently) (**Phase 5/6**). |
| Hub omissions & domain-root citations (`277` links) | `blog.html` misses `nifty-50` & `what-happens`; `calculators.html` misses `7` tools as cards | Complete directory parity on `/blog` & `/calculators` and upgrade key citations to specific official circular/FAQ URLs where verified (**Phase 5/6**). |

### Category C: Google AdSense & Privacy Policy Requirements
| Requirement | Current Deviation | Required Corrective Action |
|---|---|---|
| **No ads on utility/404 screens or reserved empty ad boxes prior to approval** | `salary-hike-calculator.html:456–679` retains **`3` hidden `<ins class="adsbygoogle">` divs**; `404.html:6–7` embeds `adsbygoogle.js`. | Remove empty `<ins>` ad containers from `salary-hike-calculator.html` (document old snippet in changelog/backup rather than deleting publisher account ID globally); remove AdSense `<script>` from `404.html` and evaluate suppressing Auto-Ads script on short legal templates (`/privacy`, `/terms`, `/cookies`) while preserving publisher meta/script cleanly on core content & tool pages. **Do NOT modify `ca-pub-7598871729388798` or `ads.txt`.** |
| **Strict UI safety separation** | `#cs-cookie-banner` overlaps bottom of desktop tools & occupies `123px` (`15.1%`) on mobile load (`phase0_live_report.json`). | Compact cookie sheet (`max-width: 440px` desktop bottom-left corner card; `<= 76px` compact bar mobile) so interactive calculator buttons are never obscured or mis-clicked (**Phase 3**). |
| **Consent compliance for GA4 (`G-0C93Q0VBQP`)** | Inline `gtag('config','G-0C93Q0VBQP')` executes before cookie consent (`index.html:12–17`). | Gate `gtag('config', ...)` identically inside the `data-category="analytics"` consent flow OR send explicit Consent Mode `analytics_storage: 'denied'` default updated only upon acceptance (**Phase 6** — preserve exact `G-0C93Q0VBQP` ID!). |
| **Publisher & trust clarity on legal pages** | `about.html:143`, `contact.html:143` show mutual-fund risk box inside site info; `/privacy` (`291`w) should state AdSense/GA4 cookie opt-out transparency clearly. | Replace fund-risk banner on `about`/`contact`/`author` with clean educational-publisher scope notice; verify `/privacy` & `/cookies` mention Google AdSense (`ads.google.com/settings`) & GA4 opt-out accurately (**Phase 5**). |

### Category D: Items That Only Google Can Verify (Out of Our Direct Control)
- Google AdSense automated/manual site review timing, crawl re-evaluation cadence after deploying fixes, and ultimate *"Ready to show ads"* eligibility decision.
- Live domain/DNS verification of `https://www.calculatorship.in/ads.txt` (`HTTP 200 OK`, correct MIME `text/plain`) and AdSense *Sites* console `"Authorized"` crawl check by `Mediapartners-Google`.
- Real user traffic volume, organic SERP behavior, and click quality once deployed.

---

## 2. Sequenced Execution Order (Phases 3–7)

1. **Phase 3 (Design Foundation):** Ship unified `tokens.css` variables in `style.src.css`, compact `#cs-cookie-banner`, switcher scroll indicator + `"All Tools"` link, semantic `.callout-box`, fixed `@font-face` + single font preload, `@media (prefers-reduced-motion: reduce)`, and synchronized `#critical-css`.
2. **Phase 4 (Homepage & Priority Calculators):** Apply redesigned layout to `index.html`, `/step-up` (+ optional inflation adjustment), `/budget-planner` (+ 3-color donut), `/fd-calculator`, `/lumpsum`, and fix all `6` critical math/SSR bugs + `14` unclamped tools; pass expanded `tests/calculators.test.js` (`31/31` tools).
3. **Phase 5 (Inner Guides, Legal & Content Repair):** Clean `50000-salary`, fix `contact.html` email workflow, fix `how-gold-price`, `nifty-50`, `what-happens`, expand thin guides/hubs, remove `Fixed` / `Step-Phase-Stage` / `naked comments`, resolve Verification Register facts, update `/blog` & `/calculators`.
4. **Phase 6 (Technical SEO & Policy Cleanup):** Remove `6` cloned `80c` schemas, `7` dup `FAQPage`, `&amp;` JSON-LD, dup `twitter:title`, fix GA4 consent & `4x` duplication, remove `salary-hike` hidden `<ins>` & `404` AdSense tag, patch `robots.txt:14` & `llms-full.txt:92`, verify live `curl -I` 301s.
5. **Phase 7 (Full Regression, Lighthouse & Screenshot QA):** Measure Core Web Vitals, run Chrome visual diffs (light & dark across `375/768/1440px`), verify `0` console errors, `0` broken links, `155/155` schema/SEO compliance, and prepare `FINAL_IMPLEMENTATION_REPORT.md` in Phase 8.
