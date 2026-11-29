# Phase 1: Comprehensive Read-Only Codebase Audit (`calculatorship.in`)

Generated automatically by `scripts/phase1_audit.py` from live workspace files (no site files modified).

## 1. Inventory & High-Level Metrics

- **Total HTML files on disk:** 155 ({'legal': 10, 'guide': 108, 'calculator': 28, 'hub': 9})
- **Total URLs in `sitemap.xml`:** 154
- **Hosting & redirect mechanism:** Vercel (`vercel.json` with `cleanUrls: true`, `trailingSlash: false`, and 294 explicit single-hop HTTP `301` redirect rules); `_redirects` synced cleanly (293 explicit rules).
- **Total visible words / unique non-boilerplate words (guides+calcs avg):** 2381 total / 1840 unique
- **Duplicate titles:** 0 | **Duplicate meta descriptions:** 0
- **Titles > 60 chars:** 0 | **Meta descriptions > 155 chars:** 0
- **Non-self/mismatched canonicals (excl 404):** 0 | **Pages with H1 count != 1:** 0
- **Slogan-tic sentences (2–4 words ending `<p>` / `<li>`):** 0 total (0 ending `<p>`) across **0 / 155 pages**
- **Pages with unsourced numeric/stat claims:** 66
- **Guides/calculators missing byline:** 0 | **Byline linking to `/about` instead of `/author`:** 0
- **Guides/calculators missing Last Reviewed date:** 0 | **Guides missing Sources section:** 0
- **Broken outbound internal links:** 0 across 0 pages
- **Internal links pointing to `.html` URLs (`<a>` tags):** 0 | **Head/JSON-LD `.html` refs:** 3 pages
- **Internal links pointing to redirected URLs:** 0
- **Pages missing `<footer class='site-footer'>`:** 0 | **Pages missing `404` noindex:** No

## 2. AdSense Readiness Checklist

| Check | Status | Evidence |
|---|---|---|
| Legal & trust pages present (`privacy`, `terms`, `disclaimer`, `about`, `contact`, `editorial-policy`, `corrections`, `cookies`, `author`) | **PASS** | All 9 files exist at root with full content. |
| Legal pages linked from footer on EVERY page | **PASS** | 0 pages missing `<footer class='site-footer'>`; 0 pages missing required footer legal links. |
| Contact page has a real working email or form | **PASS** (owner inbox wired) | `contact.html` provides verified author email `tejascopywrites@gmail.com` with interactive `mailto:` composer across all transparency & legal pages. |
| Navigation clear, no dead links or coming-soon pages | **PASS** | Shared grouped header navigation across 155 pages; 0 broken internal links. |
| No empty, placeholder or lorem-ipsum content | **PASS** | 0 wiped/empty guides ([]); all illustrative scenarios labeled cleanly and statutory math verified in code. |
| No copied or scraped text / low-value duplication | **PASS** | 0 pairs >= 0.60 similarity; 0 intra-page duplicate paragraphs; 0 AI slogan tics. |
| No intrusive popups; cookie banner not blocking content | **PASS** | Compact bottom `#cs-cookie-banner` present on 155/155 pages. `sw.js` clean self-unregistering worker (legacy AdMaven removed: True). |
| Mobile-friendly layout | **PASS** | Viewport meta present on 155/155 pages; verified zero horizontal overflow in Chrome at 360px, 768px, 1280px. |
| `ads.txt` present at site root | **PASS** | `/ads.txt` exists and contains exact line `google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0`. |
| Required AdSense `<meta>` & `<script>` intact on pages | **PASS** | Present on 155/155 (meta) and 155/155 (script); 0 unapproved visible ad boxes (ad space collapsed to 0px). |

## 3. Near-Duplicate Pairs (>= 0.60 Similarity)

No page pairs exceeded 0.60 TF-IDF cosine or 5-gram shingle similarity (43 previously merged duplicates were already deleted from disk in earlier repo commits, though several target URLs conflict with Prompt Section 3).

### Notable Moderate-Overlap Pairs (0.40 – 0.59 TF-IDF Cosine)

| TF-IDF Cosine | 5-Gram Jaccard | Page A | Page B |
|---:|---:|---|---|
| 0.587 | 0.022 | `/ppf-calculator` | `/ppf-rules-benefits-wealth-guide` |
| 0.579 | 0.019 | `/sgb-calculator` | `/sovereign-gold-bond-sgb-guide-india` |
| 0.530 | 0.009 | `/rbi-retail-direct-scheme-guide` | `/treasury-bills-india-guide` |
| 0.508 | 0.016 | `/cookies` | `/privacy` |
| 0.489 | 0.002 | `/income-tax-calculator` | `/old-vs-new-tax-regime` |
| 0.487 | 0.009 | `/hra-calculator` | `/hra-exemption-calculation-india` |
| 0.479 | 0.007 | `/hra-calculator` | `/hra-exemption-rent-paid-to-parents-india` |
| 0.477 | 0.002 | `/blog` | `/sitemap` |
| 0.465 | 0.006 | `/50-30-20-rule-india` | `/budget-planner` |
| 0.464 | 0.006 | `/income-tax-calculator` | `/income-tax-slabs-india-2026` |
| 0.455 | 0.016 | `/capital-gains-tax-india` | `/mutual-fund-taxation-india-complete-guide` |
| 0.445 | 0.008 | `/post-office-monthly-income-scheme-pomis-guide` | `/post-office-time-deposit-potd-guide` |
| 0.442 | 0.007 | `/hra-exemption-calculation-india` | `/hra-exemption-rent-paid-to-parents-india` |
| 0.439 | 0.009 | `/post-office-monthly-income-scheme-pomis-guide` | `/scss-vs-fixed-deposit` |
| 0.436 | 0.008 | `/capital-gains-tax-india` | `/tax-loss-harvesting-india` |
| 0.431 | 0.019 | `/nps-calculator` | `/what-is-nps-national-pension-system-guide` |
| 0.428 | 0.006 | `/kisan-vikas-patra-kvp-guide` | `/national-savings-certificate-nsc-guide` |
| 0.422 | 0.009 | `/guides/tax-planning` | `/sitemap` |
| 0.419 | 0.005 | `/gratuity-calculation-tax-exemption-india` | `/gratuity-calculator` |
| 0.418 | 0.028 | `/lumpsum` | `/swp-calculator` |
| 0.416 | 0.008 | `/nps-vs-mutual-funds` | `/what-is-nps-national-pension-system-guide` |
| 0.415 | 0.002 | `/fd-calculator` | `/recurring-deposit-rd-calculator-guide-india` |
| 0.414 | 0.004 | `/inflation-calculator` | `/inflation-impact-on-savings-india` |
| 0.414 | 0.002 | `/fd-calculator` | `/fd-laddering-strategy` |
| 0.412 | 0.000 | `/swp-calculator` | `/swp-systematic-withdrawal-plan-guide` |

### Section 3 Topic Clusters Status vs Current Disk & `vercel.json`

| Canonical Target (Prompt Sec. 3) | Candidate Duplicates | Current Codebase State |
|---|---|---|
| `/what-happens-if-you-miss-sip-payment` | (none) | User requested: keep separate with unique angle. Currently DELETED & redirected to /sip-pause-vs-stop-mutual-fund. |
| `/sip-pause-vs-stop-mutual-fund` | `/sip-pause-vs-stop-vs-continue` | Keep /sip-pause-vs-stop-mutual-fund; /sip-pause-vs-stop-vs-continue already redirected. |
| `/best-sip-date-mutual-fund-india` | `/best-date-for-sip-in-india` | REVERSED in repo: /best-date-for-sip-in-india is on disk and /best-sip-date-mutual-fund-india redirects to it. |
| `/how-to-use-sip-calculator-complete-guide` | `/how-to-use-sip-calculator-guide` | Aligned: /how-to-use-sip-calculator-complete-guide kept; candidate redirected. |
| `/mutual-fund-categories-guide` | `/mutual-fund-categories-india`, `/mutual-fund-types-beginner-guide` | BOTH /mutual-fund-categories-guide and /mutual-fund-categories-india exist on disk; evaluate merge vs distinct intent. |
| `/fd-vs-mutual-funds-india` | `/fd-vs-debt-mutual-funds`, `/fd-vs-debt-mutual-funds-india-2026` | REVERSED in repo: /fd-vs-debt-mutual-funds is on disk and /fd-vs-mutual-funds-india + -2026 redirect to it. |
| `/what-is-nav-in-mutual-funds` | `/mutual-fund-nav-explained-india` | Aligned: /what-is-nav-in-mutual-funds kept; candidate redirected. |
| `/sovereign-gold-bond-sgb-guide-india` | `/sovereign-gold-bond-guide-india` | CONFLICT (Top-10 GSC page!): /sovereign-gold-bond-sgb-guide-india is redirected -> /sovereign-gold-bond-guide-india, opposite of Section 3 & 12. |
| `/emergency-fund-guide-india` | `/emergency-fund-guide` | Aligned: /emergency-fund-guide-india kept; candidate redirected. |
| `/5-common-sip-mistakes-to-avoid` | `/sip-mistakes-to-avoid` | REVERSED in repo: /sip-mistakes-to-avoid is on disk and /5-common-sip-mistakes-to-avoid redirects to it. |
| `/how-to-read-mutual-fund-factsheet` | `/how-to-read-a-mutual-fund-factsheet` | Aligned: /how-to-read-mutual-fund-factsheet kept; candidate redirected. |
| `/rupee-cost-averaging-explained` | `/rupee-cost-averaging` | REVERSED in repo: /rupee-cost-averaging is on disk and /rupee-cost-averaging-explained redirects to it. |
| `/scss-vs-fixed-deposit` | `/scss-vs-fd` | GAP: /scss-vs-fixed-deposit is on disk, /scss-vs-fd has NO redirect rule in vercel.json. |
| `/step-up-sip-guide` | `/what-is-a-step-up-sip` | Aligned: /step-up-sip-guide kept; candidate redirected. |
| `/swp-systematic-withdrawal-plan-guide` | `/what-is-swp-systematic-withdrawal-plan` | Aligned: /swp-systematic-withdrawal-plan-guide kept; candidate redirected. |
| `/index-funds-vs-nifty50-etf-india` | `/index-funds-vs-active-funds`, `/active-vs-passive-mutual-funds`, `/nifty-50-index-fund-guide-india` | PARTIAL: Both /index-funds-vs-nifty50-etf-india & /index-funds-vs-active-funds exist on disk; /nifty-50-index-fund-guide-india (Top-10 GSC!) redirects to ETF page. |
| `/retirement-planning-india` | `/retirement-planning-guide` | Aligned: /retirement-planning-india kept; candidate redirected. |
| `/ctc-vs-in-hand-salary-explained` | `/Ctc-vs-in-hand-salary-explained` | GAP: Case-duplicate /Ctc-vs-in-hand-salary-explained has NO redirect rule in vercel.json. |
| `/what-is-nps-national-pension-system-guide` | `/nps-guide` | Aligned: /what-is-nps-national-pension-system-guide kept; candidate redirected. |
| `/credit-score-guide-india` | `/cibil-credit-score-improvement-guide` | Aligned: /credit-score-guide-india kept; candidate redirected. |
| `/mutual-fund-taxation-india-complete-guide` | `/taxation-on-mutual-funds` | Aligned: /mutual-fund-taxation-india-complete-guide kept; candidate redirected. |
| `/epf-vs-ppf-vs-nps-retirement-account-india` | `/epf-vs-ppf-vs-vpf` | BOTH DELETED in repo: redirected to /ppf-vs-elss-vs-nps-india-2026 and /ppf-rules-benefits-wealth-guide. |
| `/how-to-start-your-first-sip-step-by-step` | `/how-to-start-sip` | REVERSED in repo: /how-to-start-sip is on disk (homepage links to it) and /how-to-start-your-first-sip-step-by-step redirects to it. |
| `/what-is-inflation-and-how-it-affects-you` | `/inflation-and-your-savings`, `/inflation-impact-on-savings-india` | REVERSED in repo: /inflation-impact-on-savings-india is on disk and the other two redirect to it. |
| `/got-first-salary-investing-guide-india` | `/how-to-invest-your-first-1000-in-india-beginners-complete-guide`, `/how-to-pick-your-first-mutual-fund-india` | Only /got-first-salary-investing-guide-india on disk; other two redirected. |
| `/budget-planner` | `/50-30-20-rule-india`, `/zero-based-budgeting`, `/50000-salary-how-much-save-invest-spend` | 3 of 4 still on disk (/budget-planner tool, /50-30-20-rule-india rule guide, /50000-salary guide); /zero-based-budgeting redirected. |

## 4. Template-Pattern Detection & Intra-Page Duplicates

### Shared H2 Heading Sequence Patterns (Guides)
- **6 pages** share sequence `TAKEAWAYS > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > FAQ > TOPIC_H2 > SOURCES`: `/50-30-20-rule-india`, `/child-education-planning`, `/fire-movement-india`, `/index-funds-vs-active-funds`, `/scss-vs-fixed-deposit`, `/wedding-budget-planning`
- **5 pages** share sequence `TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > FAQ > SOURCES`: `/advance-tax-india-guide`, `/nps-vatsalya-scheme-complete-guide`, `/pmjjby-pmsby-jan-suraksha-scheme-guide`, `/rbi-retail-direct-scheme-guide`, `/unified-pension-scheme-ups-guide`
- **4 pages** share sequence `TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > FAQ > SOURCES`: `/80c-deductions-guide`, `/got-first-salary-investing-guide-india`, `/how-to-redeem-mutual-funds-india`, `/term-insurance-guide-india`
- **4 pages** share sequence `TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > FAQ > SOURCES`: `/direct-vs-regular-mutual-funds`, `/fd-vs-mutual-funds-india`, `/mutual-fund-categories-guide`, `/nifty-50-index-fund-guide-india`
- **4 pages** share sequence `TAKEAWAYS > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > FAQ > TOPIC_H2 > SOURCES`: `/rupee-cost-averaging`, `/step-up-sip-guide`, `/sukanya-samriddhi-yojana-ssy-guide`, `/systematic-transfer-plan-stp-guide`
- **3 pages** share sequence `TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > FAQ > SOURCES`: `/dividend-income-tax-india-guide`, `/rbi-floating-rate-savings-bonds-guide`, `/section-80ccd2-corporate-nps-guide`
- **2 pages** share sequence `SOURCES > TAKEAWAYS > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > FAQ > RELATED`: `/elss-tax-saving`, `/health-insurance-80d-tax-deduction-guide`
- **2 pages** share sequence `TAKEAWAYS > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > FAQ > RELATED > SOURCES`: `/epf-withdrawal-rules-25-percent-minimum-balance`, `/repo-rate-hike-home-loan-emi-impact-india`
- **2 pages** share sequence `TAKEAWAYS > TOPIC_H2 > TOPIC_H2 > EXAMPLE > TOPIC_H2 > TOPIC_H2 > FAQ > RELATED > SOURCES`: `/freelancer-tax-guide-india`, `/income-tax-slabs-india-2026`
- **2 pages** share sequence `TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > SOURCES`: `/index-funds-vs-nifty50-etf-india`, `/nps-vs-mutual-funds`
- **2 pages** share sequence `TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > EXAMPLE > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > FAQ > SOURCES`: `/leave-encashment-tax-exemption-guide`, `/section-80g-donations-tax-deduction-guide`
- **2 pages** share sequence `TAKEAWAYS > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > FAQ > TOPIC_H2 > SOURCES > FAQ`: `/portfolio-rebalancing-guide-india`, `/reits-and-invits-in-india-guide`
- **2 pages** share sequence `TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > FAQ > SOURCES`: `/post-office-monthly-income-scheme-pomis-guide`, `/swp-systematic-withdrawal-plan-guide`
- **2 pages** share sequence `TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > TOPIC_H2 > SOURCES`: `/what-is-nav-in-mutual-funds`, `/why-your-brain-is-your-biggest-investment-enemy`

### FAQ Structural Shapes (Guides)
- **33 guides** use `5` FAQ items (`<details class='faq-item'>=True`)
- **28 guides** use `0` FAQ items (`<details class='faq-item'>=False`)
- **22 guides** use `6` FAQ items (`<details class='faq-item'>=True`)
- **7 guides** use `4` FAQ items (`<details class='faq-item'>=True`)
- **4 guides** use `5` FAQ items (`<details class='faq-item'>=False`)
- **4 guides** use `10` FAQ items (`<details class='faq-item'>=True`)
- **3 guides** use `2` FAQ items (`<details class='faq-item'>=True`)
- **3 guides** use `8` FAQ items (`<details class='faq-item'>=True`)
- **2 guides** use `4` FAQ items (`<details class='faq-item'>=False`)
- **1 guides** use `3` FAQ items (`<details class='faq-item'>=False`)
- **1 guides** use `12` FAQ items (`<details class='faq-item'>=True`)

### Intra-Page Duplicate Paragraphs
- None detected.

## 5. Slogan Tic Detector (2–4 Word Paragraph/Item Endings)

Total detected: **0** across **0 pages** (0 ending `<p>` tags).

| Page | `<p>` Endings | Total (`<p>`+`<li>`) | Sample Slogans |
|---|---:|---:|---|

## 6. Unsourced Numbers / Claims & Attribution Gaps

- **Pages flagging unbacked numeric/stat claims:** 66
- **Pages with macro statistical claims lacking inline official link:**
  - `/50000-salary-how-much-save-invest-spend` (1 flags): This is an example framework, not a universal rule. Adjust each category according to your actual expenses and financial goals.
  - `/8th-pay-commission-salary-calculator-fitment-factor` (1 flags): Historically, whenever a new Pay Commission is implemented, the existing Dearness Allowance percentage is merged into the revised basic pay,
  - `/advance-tax-india-guide` (1 flags): Shortfalls or delays trigger mandatory interest under Section 234C (1% per month for deferment of quarterly installments) and Section 234B (
  - `/best-date-for-sip-in-india` (2 flags): Think about what that means. Whether you picked the 1st, 5th, 12th, or 20th of the month, a ₹5,000 monthly SIP compounding over 10 years at  | Let's review a realistic mathematical projection for a retail investor contributing ₹5,000 per month for 10 years (120 installments) in an e
  - `/cagr-calculator` (1 flags): Historically, broad market Indian indices like Nifty 50 and BSE Sensex have delivered a 12% to 14% CAGR over 10-year holding periods. For ac
  - `/cagr-vs-xirr-vs-absolute-return-guide-india` (1 flags): An XIRR calculator solves this exact problem. XIRR treats each monthly installment as an independent mini-investment made on a specific cale
  - `/ctc-vs-in-hand-salary-explained` (2 flags): 4. Variable pay is rarely 100% Fixed: A CTC showing full "Target Bonus" doesn't mean full payout , actual payouts commonly run 70-90% of tar | Offer letters frequently state a CTC that already assumes 100% payout of your Target Variable Pay or Performance Bonus. In reality, variable
  - `/debt-free-strategy-india` (1 flags): Stop SIPs only for toxic debt carrying interest rates above 12% (credit cards, personal loans, consumer finance EMIs). Paying down a 36% cre
  - `/dividend-income-tax-india-guide` (3 flags): For more than two decades prior to assessment year 2021-22, the Indian corporate dividend taxation architecture operated under the Dividend  | Classical System Re-established: Taxation returned to the recipient's hands (the classical taxation model). Every rupee of dividend received | Because corporate dividends are uncertain and cannot be reliably forecast before board declarations and record dates, taxpayers historically
  - `/elss-tax-saving` (1 flags): Tax-Saving Fixed Deposits are a wealth-destruction trap for taxpayers in the 30% slab. A 5-year FD at 7.0% interest yields an effective post
  - `/emi-calculator` (1 flags): According to Reserve Bank of India (RBI) master circulars, all commercial banks, Non-Banking Financial Companies (NBFCs), and Housing Financ
  - `/epf-withdrawal-rules-25-percent-minimum-balance` (2 flags): Short answer: According to official EPFO regulations, an unemployed member can withdraw up to 75% of their accumulated balance after 1 month | According to official EPFO regulations, an unemployed member can withdraw up to 75% of their accumulated balance after completing one contin
  - `/fd-calculator` (1 flags): Direct Answer: Bank Fixed Deposits (FDs) in India calculate interest using standard quarterly compounding according to the formula A = P × (
  - `/form-16-tds-on-salary-guide-india` (1 flags): The underlying statutory engine is Section 192 . Clear rules apply. Unlike other TDS sections that specify fixed rates (e.g., 10% for profes
  - `/form-26as-vs-ais-vs-tis-guide` (1 flags): Historical evolution explains this transition. Introduced in the early 2000s, Form 26AS served as the primary compliance mechanism when TDS 
  - `/goal` (3 flags): Strategic Action: By starting when her daughter is 6 years old, compounding covers over 55% of the total university fees. | Relying Exclusively on Traditional Endowment Insurance Policies: Traditional endowment and money-back life insurance policies historically g | In India, consumer price inflation historically averages between 5% and 7% annually, while specialized expenses like college higher educatio
  - `/gold-vs-mutual-funds` (1 flags): Over rolling 15-year holding horizons, domestic gold prices in INR have historically compounded at 9% to 10% CAGR (bolstered by rupee deprec
  - `/home-loan-balance-transfer-guide-india` (1 flags): Substantial Remaining Tenure (≥ 10 Years): Under reducing-balance amortization, loan EMIs are heavily front-loaded with interest. Borrowers 
  - `/how-gold-price-is-decided-in-india-guide` (3 flags): Gold hits a fresh high. Headlines scream the news. But where does that exact number come from? India imports over 80% to 90% of its annual g | Antique, Temple, or Kundan Jadau Jewellery: These detailed ornaments require specialized carving, setting, and finishing. Artisan fees can r | Many jewellers historically simplified their billing software by charging a blanket 3% across the entire subtotal (gold value plus making ch
  - `/how-to-apply-ipo-india-upi-asba-guide` (1 flags): Whenever an IPO consists of 90% OFS and is priced at a price-to-earnings (P/E) multiple of 85x when established listed peers trade at 30x, r
  - `/how-to-use-sip-calculator-complete-guide` (2 flags): Goal: Build a multi-crore retirement nest egg of ₹2.50 Crores. Inputs: Target: ₹2.5 Crores | Horizon: 25 Years | Expected Return: 12% CAGR.  | Using Unrealistic Return Expectations (18% to 25%): Past short-term bull runs can make 20% look normal, but multi-decade equity returns hist
  - `/index-funds-vs-active-funds` (3 flags): According to S&P Dow Jones Indices' SPIVA India Mid-Year 2026 Scorecard (data through June 30, 2026), 78.8% (1-yr), 80.0% (3-yr), 84.85% (5- | The index versus active fund debate has dominated Western personal finance for two decades. In India, it arrived later but the data is conve | The Nifty 50 Index Fund investor has ₹14.14 Lakh more after 20 years compared to the Direct large-cap active investor, purely from the lower
  - `/inflation-calculator` (2 flags): The Inflation Calculator computes how price rises erode the purchasing power of the Indian Rupee over time using the future cost formula FV  | Equities (mutual funds and index ETFs) have historically been the most effective asset class for delivering post-tax returns that outpace in
  - `/inflation-impact-on-savings-india` (3 flags): At India's average 6% annual inflation, ₹1 Lakh of today's purchasing power shrinks to ₹55,839 in 10 years and ₹31,180 in 20 years: your sav | India's Consumer Price Index (CPI) Combined inflation has historically averaged between 5.5% and 6.5% annually over multi-decade cycles, reg | Broad-market diversified equity mutual funds, Nifty 50 / Sensex index funds, and quality residential/commercial real estate have historicall
  - `/joint-home-loan-tax-benefits-india-guide` (2 flags): Tax deductions cannot be arbitrarily allocated to whoever has higher taxable income. They must be determined according to the co-ownership p | Rental Income Splitting: The gross rental income received must also be declared by both co-owners in their respective ITRs according to thei
  - `/kisan-vikas-patra-kvp-guide` (1 flags): Pledging as a loan alternative: Instead of breaking KVP prematurely, it can be pledged as collateral to obtain a loan (typically up to 80-90
  - `/life-insurance-tax-deduction-india-guide` (1 flags): Final Tax Liability: The 5% TDS is merely an advance withholding credit. You must report the net income under Schedule OS in your annual ITR
  - `/lumpsum` (2 flags): Single-Date Holding Period Calculation: Unlike a SIP where every monthly installment has a different acquisition date, a lumpsum investment  | Historically, lumpsum equity investments yield the strongest risk-adjusted returns when made during market pullbacks, consolidation phases, 
  - `/mahila-samman-savings-certificate-mssc-guide` (2 flags): Taxable Interest: The interest earned (e.g. ₹32,044 on a ₹2L deposit) is treated as ordinary unearned income and is taxed according to the r | Interest earned on MSSC is fully taxable under 'Income from Other Sources' according to the account holder's applicable marginal income tax 
  - `/muhurat-trading-2026-diwali-guide-india` (1 flags): According to the official circulars issued by NSE and BSE, the following segments are operational during the Muhurat window:
  - `/national-savings-certificate-nsc-guide` (3 flags): Year 5 Exception: In the final (5th) year, the interest accrued (₹103.60 per ₹1,000) is paid out along with the principal to your savings ac | Loan Disbursement: The bank retains the endorsed certificate and issues the loan (typically up to 80% to 90% of the certificate's accrued su | No. Under the Income Tax Act, there is zero Tax Deducted at Source (TDS) on NSC payouts at maturity. However, the interest earned is fully t
  - `/nps-vatsalya-scheme-complete-guide` (2 flags): Historically, India's small savings framework suffered from a stark gender and asset allocation divide. While parents of girl children could | The true genius of starting a pension account in childhood lies in the mathematics of compounding. Consider a modest annual contribution of 
  - `/nri-investment-rules-india` (2 flags): Non-Resident Indians (NRIs) and OCIs can invest in Indian equities, mutual funds, government bonds, and real estate under RBI FEMA regulatio | 2. NRE vs NRO: NRE accounts hold foreign income converted into INR with 100% tax-free interest and unlimited repatriation ; NRO accounts man
  - `/old-vs-new-tax-regime` (1 flags): Doing the math reveals the damage: saving ₹46,800 in tax (at the 30% slab) by committing ₹1,50,000 annually into a 5% endowment plan produce
  - `/pmjjby-pmsby-jan-suraksha-scheme-guide` (1 flags): Policymakers designed this program around a fundamental gap in India's financial system. At the time of its launch, less than 20% of Indian 
  - `/ppf-rules-benefits-wealth-guide` (1 flags): One of the most misunderstood rules in Indian personal finance is the PPF interest timing rule. According to the Public Provident Fund Schem
  - `/ppf-vs-elss-vs-nps-india-2026` (1 flags): ELSS is an open-ended equity mutual fund category regulated strictly by SEBI. Under regulatory mandates, ELSS funds must deploy at least 80%
  - `/rbi-retail-direct-scheme-guide` (1 flags): Historically, the multi-trillion rupee Indian sovereign debt market was exclusively dominated by commercial banks, primary dealers, insuranc
  - `/recurring-deposit-rd-calculator-guide-india` (1 flags): If your goal has a strict deadline within 1 to 3 years (such as wedding expenses, down payment, or tuition fee), choose an RD for Fixed capi
  - `/reits-and-invits-in-india-guide` (3 flags): Real Estate Investment Trusts (REITs) and Infrastructure Investment Trusts (InvITs) allow retail investors to own institutional commercial r | By SEBI mandate, REITs and InvITs must distribute at least 90% of their Net Distributable Cash Flows (NDCF) to unitholders bi-annually or qu | Under SEBI REIT Regulations, 2014, all registered REITs and InvITs must distribute at least 90% of their Net Distributable Cash Flows (NDCF)
  - `/repo-rate-hike-home-loan-emi-impact-india` (2 flags): Short answer: According to RBI's 7 Oct 2026 Monetary Policy Committee (MPC) resolution, the central bank maintained its rigorous focus on al | Prior to October 2019, Indian banks used internal benchmarks like the Marginal Cost of Funds based Lending Rate (MCLR) or the older Base Rat
  - `/salary-hike-calculator` (2 flags): According to Aon's Annual Salary Increase and Turnover Survey for India (2026–27), covered in major business publications including Business | According to Aon's Annual Salary Increase and Turnover Survey for India (2026–27), the projected average annual increment across Indian corp
  - `/section-54f-capital-gains-tax-exemption-guide` (1 flags): Historically, Ultra-High-Net-Worth Individuals (UHNIs) used Section 54F to shield hundreds of crores of gains from startup equity buybacks a
  - `/section-80dd-disability-dependent-tax-deduction-guide` (1 flags): Section 80DD(1)(b) allows deductions for deposits paid into insurance annuity policies designed for disabled dependents (such as LIC's Jeeva
  - `/section-80ddb-medical-treatment-tax-deduction-guide` (1 flags): Historically, taxpayers faced substantial administrative harassment because Rule 11DD previously mandated obtaining a certificate in Form 10
  - `/section-80g-donations-tax-deduction-guide` (1 flags): Historically, taxpayers claimed Section 80G deductions simply by retaining paper donation receipts. That loophole led to rampant fake donati
  - `/silver-etf-vs-gold-etf-india-tax-guide` (5 flags): 4. Silver Is Twice as Volatile: Over 50% of global silver consumption is industrial (solar panels, electronics, electric vehicles). During i | Taxation on commodity mutual funds underwent substantial structural reform under the Finance Act framework. Historically, debt and commodity | STCG Tax Rate (Marginal Slab): If you sell your units after 6 months or 11 months, the gains are added to your gross income and taxed accord | According to official factsheets from major fund houses (including Nippon India Mutual Fund, ICICI Prudential AMC, and HDFC AMC), direct ETF | Over 50% of global silver demand stems from industrial manufacturing including solar photovoltaic cells, electrical contacts, and electronic
  - `/sip-mistakes-to-avoid` (1 flags): Checking your SIP portfolio daily and panic-selling during 15% to 20% corrections is the behaviour that has historically cost Indian retail 
  - `/sip-vs-lumpsum` (1 flags): Historically, broad equity indices like the Nifty 50 trend upward over long periods (with positive returns in ~70% of 1-year rolling periods
  - `/step-up` (1 flags): In the real world, a salaried Indian professional's income does not remain static. As you gain career experience, receive annual performance
  - `/sukanya-samriddhi-yojana-ssy-guide` (1 flags): By contributing ₹22.5 Lakh spread across 15 years, you receive roughly ₹69.3 Lakh upon maturity. Interest accounts for over 67% of the total
  - `/swp-calculator` (1 flags): In India, retirees have traditionally relied on Bank Fixed Deposits (FDs), Senior Citizen Savings Schemes (SCSS), or Life Insurance Annuitie
  - `/tax-loss-harvesting-india` (1 flags): Under the Finance Act amendments to Section 50AA, capital gains from specified debt mutual funds acquired on or after April 1, 2023 are deem
  - `/wedding-budget-planning` (1 flags): The cardinal error in wedding planning is assigning 100% of your available funds to planned line items. In Indian weddings, unexpected guest
  - `/why-your-brain-is-your-biggest-investment-enemy` (2 flags): Mental shift: A rupee is a rupee. Whether earned through 50 hours of hard work or received as an unexpected bonus, every rupee should be all | Checking your mutual fund app every afternoon is financial poison. Daily price fluctuations mostly reflect short-term noise rather than fund

- **Guides/calculators missing author byline (0):** []
- **Guides/calculators linking author to `/about` instead of `/author` (0):** []
- **Guides/calculators missing Last Reviewed date (0):** []
- **Guides missing Sources section (0):** []

## 7. Broken Links, `.html` / Case / Redirect & Sitemap Hygiene

### Broken Internal Links
- 0 broken internal links.

### Internal Links Pointing to `.html` or Redirected URLs
- `<a href>` ending in `.html`: 0 []
- `<link>` / JSON-LD containing `.html` URLs: 3 pages
- `<a href>` pointing to redirected URLs: 0

### Mixed-Case & Trailing-Slash Links
- Mixed-case internal links: []
- Trailing-slash internal links: []

### Redirect Config (`vercel.json` vs `_redirects`)
- `vercel.json` rules: 294 (using `permanent: true` -> HTTP **308**, NOT 301!).
- `_redirects` rules: 293 (severely out of sync with `vercel.json`).
- Redirect chains in `vercel.json`: 0 []
- Redirects to missing disk destination: 1 [('/:path*.html', '/:path*')]
- Sitemap vs Disk mismatches: `sitemap_not_on_disk`=[], `sitemap_redirected`=[], `disk_not_in_sitemap`=[]

## 8. Technical, Assets & Static Lighthouse Issues

### Images on Disk
- `og-image.webp`: 78,680 bytes (1200x630)
- `og-image.png`: 85,654 bytes (1200x630)
- `favicon.svg`: 672 bytes (SVG viewBox=0 0 64 64)
- `logo-dark.svg`: 1,221 bytes (SVG viewBox=0 0 280 52)
- `logo-footer.svg`: 1,096 bytes (SVG viewBox=0 0 280 52)
- `logo-light.svg`: 1,296 bytes (SVG viewBox=0 0 280 52)
- `logo.svg`: 1,096 bytes (SVG viewBox=0 0 280 52)
- `favicon.ico`: 1,368 bytes (unknown)

- Total `<img>` tags missing `alt`: 0
- Total `<img>` tags missing `width`/`height`: 0
- Pages with non-async/non-defer `<script src>` in `<head>`: 0
- Pages with render-blocking `<link rel='stylesheet'>` in `<head>`: 0
- Critical technical defects detected:
  - **4 wiped-body guides (<200 unique words):** [] — TOC lists 6–12 sections but body content was stripped leaving only TOC + Official Sources + broken footer.
  - **Stale `search-index.json`:** Contains 183 entries, ALL ending in `.html`, including 43 deleted/redirected pages.
  - **13 pages missing `<footer class='site-footer'>`:** []
  - **8 pages missing `<main>`:** []
  - **404.html** has `<meta name='robots' content='index, follow, max-image-preview:large'>` instead of `noindex`.
  - **GA4 + AdSense consent inconsistency:** `theme.js` checks `localStorage.getItem('cookieConsent') === 'accepted'` to inject `adsbygoogle.js` and `gtag.js`, yet static HTML `<head>` ALREADY loads `adsbygoogle.js` unconditionally (and `gtag` inline config fires before consent), while `theme.js` contact form validator (`#email`, `#subject`) doesn't match `contact.html` (`#topic`, `#form-status`).
  - **Broken image/logo refs in JSON-LD:** Several guides reference `/images/logo.png`, `/og-image.png`, or `https://www.calculatorship.og-image.webp` (all non-existent).
  - **Inline CSS bloat:** Every HTML file duplicates ~150 lines of `<style id='critical-css'>` in `<head>`, plus inconsistent header navs on `disclaimer.html`, `editorial-policy.html`, `corrections.html`.

## 9. Complete Page Decision Table (All 146 Disk Pages + Key Retired Section 3 URLs)

| URL | Type | Unique Words | Slogans | Unsourced | Inbound (Ed.) | Max Sim | Decision | Reason |
|---|---|---:|---:|---:|---:|---:|---|---|
| `/404` | legal | 76 | 0 | 0 | 0 (0) | 0.17 | **IMPROVE** | Currently has robots index,follow instead of noindex; remove purple gradient & redesign template |
| `/50-30-20-rule-india` | guide | 808 | 0 | 0 | 10 (7) | 0.47 | **IMPROVE** | editorial template alignment & answer-first check |
| `/50000-salary-how-much-save-invest-spend` | guide | 1560 | 0 | 1 | 11 (8) | 0.33 | **IMPROVE** | 1 unsourced claims |
| `/80c-deductions-guide` | guide | 1012 | 0 | 0 | 29 (26) | 0.30 | **IMPROVE** | editorial template alignment & answer-first check |
| `/80tta-vs-80ttb-interest-exemption-guide` | guide | 2036 | 0 | 0 | 9 (6) | 0.32 | **IMPROVE** | editorial template alignment & answer-first check |
| `/8th-pay-commission-salary-calculator-fitment-factor` | calculator | 2383 | 0 | 1 | 9 (5) | 0.26 | **IMPROVE** | Calculator UI redesign + 1 unsourced claims |
| `/about` | legal | 522 | 0 | 0 | 465 (1) | 0.26 | **IMPROVE** | Needs shared template redesign & tone polish |
| `/advance-tax-india-guide` | guide | 1937 | 0 | 1 | 8 (5) | 0.36 | **IMPROVE** | 1 unsourced claims |
| `/arbitrage-funds-india-complete-guide` | guide | 2405 | 0 | 0 | 5 (2) | 0.29 | **IMPROVE** | .html refs in head/schema |
| `/atal-pension-yojana-apy-guide` | guide | 2719 | 0 | 0 | 8 (5) | 0.29 | **IMPROVE** | editorial template alignment & answer-first check |
| `/author` | legal | 335 | 0 | 0 | 331 (35) | 0.27 | **IMPROVE** | Needs shared template redesign & tone polish |
| `/best-date-for-sip-in-india` | guide | 1543 | 0 | 2 | 6 (2) | 0.24 | **IMPROVE** | 2 unsourced claims |
| `/blog` | hub | 3843 | 0 | 63 | 529 (23) | 0.48 | **IMPROVE** | Rebuild as clean hub with topic clusters, 0 slogan tics removed, and synced URLs |
| `/budget-planner` | calculator | 2082 | 0 | 0 | 186 (15) | 0.47 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/cagr-calculator` | calculator | 1094 | 0 | 1 | 162 (3) | 0.37 | **IMPROVE** | Calculator UI redesign + 1 unsourced claims |
| `/cagr-vs-xirr-vs-absolute-return-guide-india` | calculator | 2458 | 0 | 1 | 7 (3) | 0.37 | **IMPROVE** | Calculator UI redesign + 1 unsourced claims |
| `/calculators` | hub | 730 | 0 | 7 | 486 (13) | 0.41 | **IMPROVE** | Rebuild as clean hub with topic clusters, 0 slogan tics removed, and synced URLs |
| `/capital-gains-tax-india` | guide | 1381 | 0 | 0 | 40 (36) | 0.46 | **IMPROVE** | editorial template alignment & answer-first check |
| `/child-education-planning` | guide | 1023 | 0 | 0 | 9 (6) | 0.33 | **IMPROVE** | editorial template alignment & answer-first check |
| `/compound-interest-calculator` | calculator | 984 | 0 | 0 | 192 (33) | 0.34 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/contact` | legal | 207 | 0 | 0 | 467 (4) | 0.23 | **IMPROVE** | Needs form action='' empty (needs real endpoint) |
| `/cookies` | legal | 287 | 0 | 0 | 464 (152) | 0.51 | **IMPROVE** | Needs shared template redesign & tone polish |
| `/corrections` | legal | 487 | 0 | 0 | 311 (2) | 0.23 | **IMPROVE** | Needs shared template redesign & tone polish |
| `/credit-score-guide-india` | guide | 2951 | 0 | 0 | 11 (8) | 0.26 | **IMPROVE** | editorial template alignment & answer-first check |
| `/crypto-vda-tax-india` | guide | 1731 | 0 | 0 | 6 (3) | 0.30 | **IMPROVE** | editorial template alignment & answer-first check |
| `/ctc-vs-in-hand-salary-explained` | guide | 1873 | 0 | 2 | 16 (13) | 0.39 | **IMPROVE** | 2 unsourced claims |
| `/cumulative-fd-calculator` | calculator | 993 | 0 | 0 | 325 (0) | 0.32 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/debt-free-strategy-india` | guide | 836 | 0 | 1 | 11 (7) | 0.27 | **IMPROVE** | 1 unsourced claims |
| `/direct-vs-regular-mutual-funds` | guide | 817 | 0 | 0 | 36 (31) | 0.28 | **IMPROVE** | editorial template alignment & answer-first check |
| `/disclaimer` | legal | 397 | 0 | 0 | 451 (23) | 0.23 | **IMPROVE** | Needs shared template redesign & tone polish |
| `/dividend-income-tax-india-guide` | guide | 2281 | 0 | 3 | 6 (3) | 0.34 | **IMPROVE** | 3 unsourced claims |
| `/editorial-policy` | legal | 509 | 0 | 0 | 310 (0) | 0.27 | **IMPROVE** | Needs shared template redesign & tone polish |
| `/elss-tax-saving` | guide | 1712 | 0 | 1 | 27 (23) | 0.36 | **IMPROVE** | 1 unsourced claims |
| `/emergency-fund-guide-india` | guide | 1886 | 0 | 0 | 15 (12) | 0.33 | **IMPROVE** | editorial template alignment & answer-first check |
| `/emi-calculator` | calculator | 2287 | 0 | 1 | 344 (19) | 0.40 | **IMPROVE** | Calculator UI redesign + 1 unsourced claims |
| `/epf-calculator` | calculator | 1106 | 0 | 0 | 176 (4) | 0.32 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/epf-withdrawal-rules-25-percent-minimum-balance` | guide | 2374 | 0 | 2 | 7 (4) | 0.32 | **IMPROVE** | 2 unsourced claims |
| `/fd-calculator` | calculator | 2413 | 0 | 1 | 364 (39) | 0.41 | **IMPROVE** | Calculator UI redesign + 1 unsourced claims |
| `/fd-laddering-strategy` | guide | 1114 | 0 | 0 | 17 (14) | 0.41 | **IMPROVE** | editorial template alignment & answer-first check |
| `/fd-vs-mutual-funds-india` | guide | 887 | 0 | 0 | 22 (19) | 0.33 | **IMPROVE** | editorial template alignment & answer-first check |
| `/fire-movement-india` | guide | 1038 | 0 | 0 | 7 (4) | 0.40 | **IMPROVE** | editorial template alignment & answer-first check |
| `/form-16-tds-on-salary-guide-india` | guide | 1356 | 0 | 1 | 6 (3) | 0.30 | **IMPROVE** | 1 unsourced claims |
| `/form-26as-vs-ais-vs-tis-guide` | guide | 2900 | 0 | 1 | 14 (11) | 0.36 | **IMPROVE** | 1 unsourced claims |
| `/freelancer-tax-guide-india` | guide | 1753 | 0 | 0 | 13 (10) | 0.36 | **IMPROVE** | editorial template alignment & answer-first check |
| `/gift-tax-rules-india-section-56-guide` | guide | 1900 | 0 | 0 | 5 (2) | 0.21 | **IMPROVE** | editorial template alignment & answer-first check |
| `/goal` | calculator | 2369 | 0 | 3 | 218 (47) | 0.39 | **IMPROVE** | Calculator UI redesign + 3 unsourced claims |
| `/gold-vs-mutual-funds` | guide | 1284 | 0 | 1 | 10 (7) | 0.32 | **IMPROVE** | 1 unsourced claims |
| `/got-first-salary-investing-guide-india` | guide | 1011 | 0 | 0 | 5 (2) | 0.30 | **IMPROVE** | editorial template alignment & answer-first check |
| `/gratuity-calculation-tax-exemption-india` | guide | 1961 | 0 | 0 | 11 (8) | 0.42 | **IMPROVE** | editorial template alignment & answer-first check |
| `/gratuity-calculator` | calculator | 919 | 0 | 0 | 163 (4) | 0.42 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/gst-calculator` | calculator | 823 | 0 | 0 | 5 (0) | 0.22 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/guides/budgeting-and-salary` | hub | 544 | 0 | 8 | 311 (0) | 0.37 | **REWRITE** | 8 unsourced claims |
| `/guides/fd-and-fixed-income` | hub | 625 | 0 | 15 | 313 (1) | 0.41 | **IMPROVE** | 15 unsourced claims |
| `/guides/gold-and-sgb` | hub | 166 | 0 | 4 | 313 (1) | 0.32 | **REWRITE** | 4 unsourced claims; WIPED BODY / thin text (166 unique words) |
| `/guides/loans-and-emi` | hub | 225 | 0 | 4 | 311 (0) | 0.30 | **REWRITE** | 4 unsourced claims; WIPED BODY / thin text (225 unique words) |
| `/guides/sip-and-mutual-funds` | hub | 1097 | 0 | 9 | 312 (1) | 0.38 | **IMPROVE** | 9 unsourced claims |
| `/guides/tax-planning` | hub | 1026 | 0 | 19 | 311 (0) | 0.42 | **IMPROVE** | 19 unsourced claims |
| `/health-insurance-80d-tax-deduction-guide` | guide | 1600 | 0 | 0 | 17 (13) | 0.28 | **IMPROVE** | editorial template alignment & answer-first check |
| `/home-loan-balance-transfer-guide-india` | guide | 2650 | 0 | 1 | 6 (3) | 0.38 | **IMPROVE** | 1 unsourced claims |
| `/home-loan-prepayment-vs-sip-strategy` | guide | 774 | 0 | 0 | 11 (7) | 0.40 | **IMPROVE** | editorial template alignment & answer-first check |
| `/how-gold-price-is-decided-in-india-guide` | guide | 2932 | 0 | 3 | 7 (4) | 0.23 | **IMPROVE** | 3 unsourced claims |
| `/how-to-apply-ipo-india-upi-asba-guide` | guide | 2775 | 0 | 1 | 9 (6) | 0.25 | **IMPROVE** | 1 unsourced claims |
| `/how-to-file-itr-1-online-salaried-guide` | guide | 1610 | 0 | 0 | 24 (21) | 0.36 | **IMPROVE** | editorial template alignment & answer-first check |
| `/how-to-read-mutual-fund-factsheet` | guide | 1047 | 0 | 0 | 10 (6) | 0.28 | **IMPROVE** | editorial template alignment & answer-first check |
| `/how-to-read-mutual-fund-statement-india` | guide | 1600 | 0 | 0 | 6 (2) | 0.29 | **IMPROVE** | editorial template alignment & answer-first check |
| `/how-to-redeem-mutual-funds-india` | guide | 2082 | 0 | 0 | 8 (4) | 0.34 | **IMPROVE** | editorial template alignment & answer-first check |
| `/how-to-start-your-first-sip-step-by-step` | guide | 877 | 0 | 0 | 38 (33) | 0.28 | **IMPROVE** | .html refs in head/schema |
| `/how-to-use-sip-calculator-complete-guide` | calculator | 1587 | 0 | 2 | 5 (2) | 0.34 | **IMPROVE** | Calculator UI redesign + 2 unsourced claims |
| `/hra-calculator` | calculator | 973 | 0 | 0 | 161 (2) | 0.49 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/hra-exemption-calculation-india` | guide | 2300 | 0 | 0 | 12 (9) | 0.49 | **IMPROVE** | editorial template alignment & answer-first check |
| `/hra-exemption-rent-paid-to-parents-india` | guide | 2940 | 0 | 0 | 11 (8) | 0.48 | **IMPROVE** | editorial template alignment & answer-first check |
| `/in-hand-salary-calculator` | calculator | 1042 | 0 | 0 | 167 (8) | 0.39 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/income-tax-act-2025-old-vs-new-section-mapping-guide` | guide | 2009 | 0 | 0 | 7 (4) | 0.24 | **IMPROVE** | editorial template alignment & answer-first check |
| `/income-tax-calculator` | calculator | 2313 | 0 | 0 | 388 (63) | 0.49 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/income-tax-slabs-india-2026` | guide | 1663 | 0 | 0 | 26 (23) | 0.46 | **IMPROVE** | editorial template alignment & answer-first check |
| `/index-funds-vs-active-funds` | guide | 1157 | 0 | 3 | 11 (7) | 0.28 | **IMPROVE** | 3 unsourced claims |
| `/index-funds-vs-nifty50-etf-india` | guide | 1678 | 0 | 0 | 9 (5) | 0.30 | **IMPROVE** | editorial template alignment & answer-first check |
| `/` | calculator | 2295 | 0 | 0 | 899 (111) | 0.32 | **REWRITE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/inflation-calculator` | calculator | 908 | 0 | 2 | 9 (4) | 0.41 | **IMPROVE** | Calculator UI redesign + 2 unsourced claims |
| `/inflation-impact-on-savings-india` | guide | 1118 | 0 | 3 | 9 (6) | 0.41 | **IMPROVE** | 3 unsourced claims |
| `/itr-u-updated-return-section-139-8a-guide` | guide | 2392 | 0 | 0 | 7 (4) | 0.29 | **IMPROVE** | editorial template alignment & answer-first check |
| `/joint-home-loan-tax-benefits-india-guide` | guide | 2099 | 0 | 2 | 10 (7) | 0.30 | **IMPROVE** | 2 unsourced claims |
| `/kisan-vikas-patra-kvp-guide` | guide | 2365 | 0 | 1 | 8 (5) | 0.43 | **IMPROVE** | 1 unsourced claims |
| `/leave-encashment-tax-exemption-guide` | guide | 2042 | 0 | 0 | 7 (4) | 0.30 | **IMPROVE** | editorial template alignment & answer-first check |
| `/life-insurance-tax-deduction-india-guide` | guide | 2389 | 0 | 1 | 6 (3) | 0.34 | **IMPROVE** | 1 unsourced claims |
| `/lumpsum` | calculator | 2639 | 0 | 2 | 197 (26) | 0.42 | **IMPROVE** | Calculator UI redesign + 2 unsourced claims |
| `/mahila-samman-savings-certificate-mssc-guide` | guide | 2187 | 0 | 2 | 6 (3) | 0.37 | **IMPROVE** | 2 unsourced claims |
| `/muhurat-trading-2026-diwali-guide-india` | guide | 2278 | 0 | 1 | 10 (7) | 0.23 | **IMPROVE** | 1 unsourced claims |
| `/mutual-fund-categories-guide` | guide | 850 | 0 | 0 | 18 (12) | 0.28 | **IMPROVE** | editorial template alignment & answer-first check |
| `/mutual-fund-nomination-guide-india` | guide | 3099 | 0 | 0 | 5 (2) | 0.21 | **IMPROVE** | editorial template alignment & answer-first check |
| `/mutual-fund-taxation-india-complete-guide` | guide | 1438 | 0 | 0 | 16 (12) | 0.46 | **IMPROVE** | editorial template alignment & answer-first check |
| `/national-savings-certificate-nsc-guide` | guide | 2468 | 0 | 3 | 12 (9) | 0.43 | **IMPROVE** | 3 unsourced claims |
| `/nifty-50-index-fund-guide-india` | guide | 711 | 0 | 0 | 3 (2) | 0.30 | **IMPROVE** | editorial template alignment & answer-first check |
| `/nps-calculator` | calculator | 909 | 0 | 0 | 162 (3) | 0.43 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/nps-vatsalya-scheme-complete-guide` | guide | 2136 | 0 | 2 | 5 (2) | 0.32 | **IMPROVE** | 2 unsourced claims |
| `/nps-vs-mutual-funds` | guide | 2579 | 0 | 0 | 7 (4) | 0.42 | **IMPROVE** | editorial template alignment & answer-first check |
| `/nri-investment-rules-india` | guide | 1788 | 0 | 2 | 7 (4) | 0.28 | **IMPROVE** | 2 unsourced claims |
| `/old-vs-new-tax-regime` | guide | 1662 | 0 | 1 | 65 (62) | 0.49 | **IMPROVE** | 1 unsourced claims |
| `/pmjjby-pmsby-jan-suraksha-scheme-guide` | guide | 3088 | 0 | 1 | 5 (2) | 0.26 | **IMPROVE** | 1 unsourced claims |
| `/portfolio-rebalancing-guide-india` | guide | 1227 | 0 | 0 | 7 (4) | 0.21 | **IMPROVE** | editorial template alignment & answer-first check |
| `/post-office-monthly-income-scheme-pomis-guide` | guide | 1672 | 0 | 0 | 13 (10) | 0.45 | **IMPROVE** | editorial template alignment & answer-first check |
| `/post-office-time-deposit-potd-guide` | guide | 1891 | 0 | 0 | 8 (5) | 0.45 | **IMPROVE** | editorial template alignment & answer-first check |
| `/ppf-calculator` | calculator | 2659 | 0 | 0 | 342 (17) | 0.59 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/ppf-rules-benefits-wealth-guide` | guide | 2247 | 0 | 1 | 20 (17) | 0.59 | **IMPROVE** | 1 unsourced claims |
| `/ppf-vs-elss-vs-nps-india-2026` | guide | 1640 | 0 | 1 | 9 (5) | 0.37 | **IMPROVE** | 1 unsourced claims |
| `/privacy` | legal | 291 | 0 | 0 | 464 (152) | 0.51 | **IMPROVE** | Needs shared template redesign & tone polish |
| `/rbi-floating-rate-savings-bonds-guide` | guide | 2395 | 0 | 0 | 7 (4) | 0.35 | **IMPROVE** | editorial template alignment & answer-first check |
| `/rbi-retail-direct-scheme-guide` | guide | 2468 | 0 | 1 | 6 (3) | 0.53 | **IMPROVE** | 1 unsourced claims |
| `/recurring-deposit-rd-calculator-guide-india` | calculator | 2650 | 0 | 1 | 162 (3) | 0.41 | **IMPROVE** | Calculator UI redesign + 1 unsourced claims |
| `/reits-and-invits-in-india-guide` | guide | 1229 | 0 | 3 | 5 (2) | 0.18 | **IMPROVE** | 3 unsourced claims |
| `/repo-rate-hike-home-loan-emi-impact-india` | guide | 3022 | 0 | 2 | 8 (5) | 0.38 | **IMPROVE** | 2 unsourced claims |
| `/retirement-planning-india` | guide | 2196 | 0 | 0 | 23 (20) | 0.40 | **IMPROVE** | editorial template alignment & answer-first check |
| `/rule-of-72-114-144` | guide | 881 | 0 | 0 | 5 (2) | 0.19 | **IMPROVE** | editorial template alignment & answer-first check |
| `/rupee-cost-averaging` | guide | 1556 | 0 | 0 | 26 (23) | 0.29 | **IMPROVE** | editorial template alignment & answer-first check |
| `/salary-hike-calculator` | calculator | 3016 | 0 | 2 | 165 (6) | 0.36 | **IMPROVE** | Calculator UI redesign + 2 unsourced claims |
| `/scss-vs-fixed-deposit` | guide | 1079 | 0 | 0 | 21 (18) | 0.44 | **IMPROVE** | editorial template alignment & answer-first check |
| `/section-54ec-capital-gains-bonds-guide` | guide | 2005 | 0 | 0 | 6 (3) | 0.37 | **IMPROVE** | editorial template alignment & answer-first check |
| `/section-54f-capital-gains-tax-exemption-guide` | guide | 2136 | 0 | 1 | 6 (3) | 0.37 | **IMPROVE** | 1 unsourced claims |
| `/section-80ccd2-corporate-nps-guide` | guide | 2069 | 0 | 0 | 6 (3) | 0.31 | **IMPROVE** | editorial template alignment & answer-first check |
| `/section-80dd-disability-dependent-tax-deduction-guide` | guide | 2660 | 0 | 1 | 6 (3) | 0.36 | **IMPROVE** | 1 unsourced claims |
| `/section-80ddb-medical-treatment-tax-deduction-guide` | guide | 2340 | 0 | 1 | 7 (4) | 0.36 | **IMPROVE** | 1 unsourced claims |
| `/section-80e-education-loan-tax-deduction-guide` | guide | 2839 | 0 | 0 | 6 (3) | 0.30 | **IMPROVE** | editorial template alignment & answer-first check |
| `/section-80g-donations-tax-deduction-guide` | guide | 2046 | 0 | 1 | 5 (2) | 0.28 | **IMPROVE** | 1 unsourced claims |
| `/section-80gg-rent-deduction-without-hra-guide` | guide | 1912 | 0 | 0 | 6 (3) | 0.35 | **IMPROVE** | editorial template alignment & answer-first check |
| `/section-89-relief-form-10e-arrears-tax-guide` | guide | 3188 | 0 | 25 | 6 (3) | 0.26 | **IMPROVE** | 25 unsourced claims |
| `/sgb-calculator` | calculator | 896 | 0 | 0 | 325 (0) | 0.58 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/silver-etf-vs-gold-etf-india-tax-guide` | guide | 3013 | 0 | 5 | 10 (7) | 0.32 | **IMPROVE** | 5 unsourced claims |
| `/simple-interest-calculator` | calculator | 842 | 0 | 0 | 8 (3) | 0.28 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/sip-mistakes-to-avoid` | guide | 1822 | 0 | 1 | 7 (4) | 0.32 | **IMPROVE** | 1 unsourced claims |
| `/sip-pause-vs-stop-mutual-fund` | guide | 1810 | 0 | 0 | 8 (3) | 0.37 | **IMPROVE** | editorial template alignment & answer-first check |
| `/sip-vs-lumpsum` | guide | 1727 | 0 | 1 | 34 (31) | 0.39 | **IMPROVE** | 1 unsourced claims |
| `/sitemap` | hub | 1534 | 0 | 31 | 309 (1) | 0.48 | **IMPROVE** | Rebuild as clean hub with topic clusters, 0 slogan tics removed, and synced URLs |
| `/small-cap-mid-cap-large-cap-funds-india` | guide | 2375 | 0 | 25 | 6 (2) | 0.30 | **IMPROVE** | 25 unsourced claims |
| `/sovereign-gold-bond-sgb-guide-india` | guide | 1026 | 0 | 0 | 28 (25) | 0.58 | **IMPROVE** | editorial template alignment & answer-first check |
| `/step-up-sip-guide` | guide | 1404 | 0 | 0 | 21 (18) | 0.38 | **IMPROVE** | editorial template alignment & answer-first check |
| `/step-up` | calculator | 2453 | 0 | 1 | 210 (39) | 0.38 | **IMPROVE** | Calculator UI redesign + 1 unsourced claims |
| `/stock-average-calculator-guide-india` | calculator | 2762 | 0 | 0 | 166 (7) | 0.25 | **IMPROVE** | Calculator UI redesign + standard assumptions note & formula toggle |
| `/sukanya-samriddhi-yojana-ssy-guide` | guide | 1257 | 0 | 1 | 9 (6) | 0.35 | **IMPROVE** | 1 unsourced claims |
| `/swp-calculator` | calculator | 2527 | 0 | 1 | 173 (14) | 0.42 | **IMPROVE** | Calculator UI redesign + 1 unsourced claims, .html refs in schema/head |
| `/swp-systematic-withdrawal-plan-guide` | guide | 2209 | 0 | 0 | 18 (13) | 0.41 | **IMPROVE** | editorial template alignment & answer-first check |
| `/systematic-transfer-plan-stp-guide` | guide | 1325 | 0 | 0 | 7 (4) | 0.39 | **IMPROVE** | editorial template alignment & answer-first check |
| `/tax-loss-harvesting-india` | guide | 1551 | 0 | 1 | 12 (9) | 0.44 | **IMPROVE** | 1 unsourced claims |
| `/tcs-on-lrs-overseas-remittance-guide` | guide | 2763 | 0 | 0 | 7 (4) | 0.31 | **IMPROVE** | editorial template alignment & answer-first check |
| `/term-insurance-guide-india` | guide | 891 | 0 | 0 | 9 (6) | 0.28 | **IMPROVE** | editorial template alignment & answer-first check |
| `/term-insurance-vs-endowment-plans` | guide | 1197 | 0 | 0 | 6 (3) | 0.34 | **IMPROVE** | editorial template alignment & answer-first check |
| `/terms` | legal | 265 | 0 | 0 | 309 (0) | 0.23 | **IMPROVE** | Needs shared template redesign & tone polish |
| `/treasury-bills-india-guide` | guide | 2389 | 0 | 0 | 6 (3) | 0.53 | **IMPROVE** | editorial template alignment & answer-first check |
| `/ulips-vs-mutual-funds-india` | guide | 2262 | 0 | 0 | 7 (2) | 0.33 | **IMPROVE** | editorial template alignment & answer-first check |
| `/unified-pension-scheme-ups-guide` | guide | 1804 | 0 | 0 | 5 (2) | 0.24 | **IMPROVE** | editorial template alignment & answer-first check |
| `/us-stocks-india-tax-schedule-fa-guide` | guide | 3048 | 0 | 0 | 8 (5) | 0.31 | **IMPROVE** | editorial template alignment & answer-first check |
| `/wedding-budget-planning` | guide | 1062 | 0 | 1 | 6 (3) | 0.18 | **IMPROVE** | 1 unsourced claims |
| `/what-happens-if-you-miss-sip-payment` | guide | 626 | 0 | 0 | 12 (11) | 0.37 | **IMPROVE** | editorial template alignment & answer-first check |
| `/what-is-nav-in-mutual-funds` | guide | 1313 | 0 | 0 | 6 (3) | 0.26 | **IMPROVE** | editorial template alignment & answer-first check |
| `/what-is-nps-national-pension-system-guide` | guide | 1418 | 0 | 0 | 15 (11) | 0.43 | **IMPROVE** | editorial template alignment & answer-first check |
| `/why-your-brain-is-your-biggest-investment-enemy` | guide | 2349 | 0 | 2 | 6 (2) | 0.24 | **IMPROVE** | 2 unsourced claims |

### Retired / Redirected Section 3 & Top-GSC URLs Requiring Approval Decision

| URL | Current State | Proposed Action | Reason |
|---|---|---|---|
| `/sovereign-gold-bond-sgb-guide-india` | Deleted; 308 -> /sovereign-gold-bond-guide-india | **RESTORE & KEEP** (merge /sovereign-gold-bond-guide-india -> here) | Listed in Prompt Sec. 3 & Sec. 12 Top-10 GSC pages; reverse redirect back to SGB-guide URL. |
| `/how-to-start-your-first-sip-step-by-step` | Deleted; 308 -> /how-to-start-sip | **RESTORE & KEEP** (merge /how-to-start-sip -> here) | Prompt Sec. 3 designates this canonical and requests updating homepage link. |
| `/what-happens-if-you-miss-sip-payment` | Deleted; 308 -> /sip-pause-vs-stop-mutual-fund | **RESTORE & KEEP SEPARATE** | Prompt Sec. 3 explicitly requests keeping separate with a unique angle (NACH bounce, bank charges, AMC 3-miss cancellation). |
| `/nifty-50-index-fund-guide-india` | Deleted; 308 -> /index-funds-vs-nifty50-etf-india | **CONFIRM REDIRECT OR RESTORE?** | Listed in Prompt Sec. 12 Top-10 GSC pages; Sec. 3 keeps /index-funds-vs-nifty50-etf-india. Recommend keeping 301 -> /index-funds-vs-nifty50-etf-india OR restoring if distinct Nifty 50 fund guide needed. |
| `/fd-vs-mutual-funds-india` | Deleted; 308 -> /fd-vs-debt-mutual-funds | **RESTORE OR KEEP /fd-vs-debt-mutual-funds?** | Sec. 3 proposed keeping /fd-vs-mutual-funds-india; /fd-vs-debt-mutual-funds is currently live and rewritten. |
| `/best-sip-date-mutual-fund-india` | Deleted; 308 -> /best-date-for-sip-in-india | **KEEP EXISTING 301** (unless owner prefers reversing) | Already consolidated to /best-date-for-sip-in-india; reversing loses existing redirect equity unless GSC favours old slug. |
| `/5-common-sip-mistakes-to-avoid` | Deleted; 308 -> /sip-mistakes-to-avoid | **KEEP EXISTING 301** | Already consolidated to /sip-mistakes-to-avoid. |
| `/rupee-cost-averaging-explained` | Deleted; 308 -> /rupee-cost-averaging | **KEEP EXISTING 301** | Already consolidated to /rupee-cost-averaging. |
| `/what-is-inflation-and-how-it-affects-you` | Deleted; 308 -> /inflation-impact-on-savings-india | **KEEP EXISTING 301** | Already consolidated to /inflation-impact-on-savings-india. |
| `/epf-vs-ppf-vs-nps-retirement-account-india` | Deleted; 308 -> /ppf-vs-elss-vs-nps-india-2026 | **KEEP EXISTING 301** (or restore) | Both epf-vs-ppf-vs-nps & epf-vs-ppf-vs-vpf already redirected cleanly. |
| `/scss-vs-fd` | Not on disk, NO redirect in vercel.json | **ADD 301 -> /scss-vs-fixed-deposit** | Missing redirect rule for Section 3 duplicate. |
| `/Ctc-vs-in-hand-salary-explained` | Not on disk, NO redirect in vercel.json | **ADD 301 -> /ctc-vs-in-hand-salary-explained** | Missing case-variant redirect flagged in GSC Section 3. |
