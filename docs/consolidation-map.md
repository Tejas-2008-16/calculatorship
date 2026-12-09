# Calculatorship Content Consolidation Map

**Branch:** `fix/consolidate`  
**Total Live HTML Files:** 100 (`15 Core/Trust + 32 Tier 1 + 22 Tier 2 + 31 Tier 3 = 100`)

---

## 1. Duplicate Group Merged

| Tier | Search Question | Keeper | Merged Page |
| :--- | :--- | :--- | :--- |
| Tier 1 | What happens if I pause, stop, or miss a SIP payment? | `/sip-pause-vs-stop-mutual-fund` | `/what-happens-if-you-miss-sip-payment` (301) |

---

## 2. Calculator History & Restoration Audit (DO NOT Restore Yet)

| Calculator | Earlier File | Removed/Changed | Replaced By | Restorable? |
| :--- | :--- | :--- | :--- | :--- |
| **Lumpsum** | `lumpsum.html` | Removed in `94f65bd` ("Remove broken old-template calculator pages") | `/?calc=lumpsum#home-calc-widget` | Yes (`94f65bd~1`) |
| **Step-Up SIP** | `step-up.html` | Removed in `94f65bd` | `/?calc=sip#home-calc-widget` | Yes (`94f65bd~1`) |
| **Goal Planner** | `goal.html` | Removed in `94f65bd` | None | Yes (`94f65bd~1`) |
| **EMI** | `emi-calculator.html` | Removed in `94f65bd` | `/?calc=emi#home-calc-widget` | Yes (`94f65bd~1`) |
| **FD** | `fd-calculator.html` | Removed in `94f65bd` | `/?calc=fd#home-calc-widget` | Yes (`94f65bd~1`) |
| **Cumulative FD** | `cumulative-fd-calculator.html` | Removed in `94f65bd` | `/?calc=fd#home-calc-widget` | Yes (`94f65bd~1`) |
| **RD** | `rd-calculator.html` | Removed after `dcd676b` | Guide `/recurring-deposit-rd-calculator-guide-india` | Yes (`dcd676b`) |
| **SWP** | `swp-calculator.html` | Removed in `94f65bd` | Guide `/swp-systematic-withdrawal-plan-guide` | Yes (`94f65bd~1`) |
| **Budget Planner** | `budget-planner.html` | Removed in `94f65bd` | Guide `/50000-salary-how-much-save-invest-spend` | Yes (`94f65bd~1`) |
| **Income Tax** | `income-tax-calculator.html` | Removed in `94f65bd` | `/?calc=tax#home-calc-widget` | Yes (`94f65bd~1`) |

---

## 3. Complete Page Inventory & Tier Reconciliation (100 Files)

### Core, Utility & Trust Pages (15)
`index.html`, `calculators.html`, `blog.html`, `about.html`, `author.html`, `contact.html`, `editorial-policy.html`, `corrections.html`, `disclaimer.html`, `privacy.html`, `cookies.html`, `terms.html`, `sitemap.html`, `styleguide.html` (`noindex`), `404.html` (`noindex`).

### Tier 1 — Calculators & Core SIP/MF Guides (32)
1. `sip.html`
2. `cagr-calculator.html`
3. `compound-interest-calculator.html`
4. `simple-interest-calculator.html`
5. `epf-calculator.html`
6. `gratuity-calculator.html`
7. `gst-calculator.html`
8. `hra-calculator.html`
9. `in-hand-salary-calculator.html`
10. `inflation-calculator.html`
11. `nps-calculator.html`
12. `scss-calculator.html`
13. `ssy-calculator.html`
14. `advance-tax-calculator.html`
15. `how-to-start-your-first-sip-step-by-step.html`
16. `how-to-use-sip-calculator-complete-guide.html`
17. `best-date-for-sip-in-india.html`
18. `monthly-sip-needed-for-1-crore-3-crore-goals.html`
19. `sip-pause-vs-stop-mutual-fund.html`
20. `sip-vs-lumpsum.html`
21. `mutual-fund-categories-guide.html`
22. `what-is-flexi-cap-fund-india-beginners.html`
23. `nifty-50-index-fund-guide-india.html`
24. `direct-vs-regular-mutual-funds.html`
25. `what-is-nav-in-mutual-funds.html`
26. `how-to-read-mutual-fund-statement-india.html`
27. `how-to-redeem-mutual-funds-india.html`
28. `mutual-fund-nomination-guide-india.html`
29. `swp-systematic-withdrawal-plan-guide.html`
30. `systematic-transfer-plan-stp-guide.html`
31. `cagr-vs-xirr-vs-absolute-return-guide-india.html`
32. `rule-of-72-114-144.html`

### Tier 2 — Other Investing, Savings & Personal Finance Guides (22)
1. `how-to-build-1-crore-corpus-30000-salary-india.html`
2. `portfolio-rebalancing-guide-india.html`
3. `emergency-fund-guide-india.html`
4. `retirement-planning-india.html`
5. `fd-interest-calculation-guide.html`
6. `fd-vs-mutual-funds-india.html`
7. `recurring-deposit-rd-calculator-guide-india.html`
8. `gold-vs-mutual-funds.html`
9. `sovereign-gold-bond-sgb-guide-india.html`
10. `how-gold-price-is-decided-in-india-guide.html`
11. `nps-vs-mutual-funds.html`
12. `senior-citizen-investment-options.html`
13. `rbi-retail-direct-scheme-guide.html`
14. `treasury-bills-india-guide.html`
15. `reits-and-invits-in-india-guide.html`
16. `stock-average-calculator-guide-india.html`
17. `term-insurance-vs-endowment-plans.html`
18. `ulips-vs-mutual-funds-india.html`
19. `pmjjby-pmsby-jan-suraksha-scheme-guide.html`
20. `credit-score-guide-india.html`
21. `home-loan-interest-and-pre-emi-guide.html`
22. `car-loan-emi-calculator-guide-india.html`

### Tier 3 — Law- or Rate-Dependent Pages (31)
1. `mutual-fund-taxation-india-complete-guide.html`
2. `unified-pension-scheme-ups-guide.html`
3. `section-80ccd2-corporate-nps-guide.html`
4. `epf-withdrawal-rules-25-percent-minimum-balance.html`
5. `repo-rate-hike-home-loan-emi-impact-india.html`
6. `8th-pay-commission-salary-calculator-fitment-factor.html`
7. `old-vs-new-tax-regime.html`
8. `income-tax-slabs-india-2026.html`
9. `income-tax-act-2025-old-vs-new-section-mapping-guide.html`
10. `tax-by-salary-guide.html`
11. `80c-deductions-guide.html`
12. `health-insurance-80d-tax-deduction-guide.html`
13. `elss-tax-saving.html`
14. `hra-exemption-rent-paid-to-parents-india.html`
15. `advance-tax-india-guide.html`
16. `dividend-income-tax-india-guide.html`
17. `form-26as-vs-ais-vs-tis-guide.html`
18. `how-to-file-itr-1-online-salaried-guide.html`
19. `leave-encashment-tax-exemption-guide.html`
20. `life-insurance-tax-deduction-india-guide.html`
21. `section-80gg-rent-deduction-without-hra-guide.html`
22. `national-savings-certificate-nsc-guide.html`
23. `kisan-vikas-patra-kvp-guide.html`
24. `post-office-monthly-income-scheme-pomis-guide.html`
25. `post-office-time-deposit-potd-guide.html`
26. `scss-vs-fixed-deposit.html`
27. `rbi-floating-rate-savings-bonds-guide.html`
28. `sukanya-samriddhi-yojana-ssy-guide.html`
29. `silver-etf-vs-gold-etf-india-tax-guide.html`
30. `ctc-vs-in-hand-salary-explained.html`
31. `50000-salary-how-much-save-invest-spend.html`


---

## 4. Topic-Distinct Redirects (Awaiting Decision: Merge vs 410)

> [!NOTE]
> These redirects are left unchanged in `vercel.json` for now. Review the unique useful sections below to decide whether to merge into a keeper or return 410.

| Redirected Slug | Current Target | Unique Useful Sections (if restored/merged) |
| :--- | :--- | :--- |
| `/sip-during-market-crash` | Keeper in `vercel.json` | Bear-market rupee-cost-averaging math & drawdown recovery table |
| `/sip-goal-planning-guide` | Keeper in `vercel.json` | Goal-based SIP step-up formula & milestone bucket table |
| `/rupee-cost-averaging`, `/rupee-cost-averaging-explained` | Keeper in `vercel.json` | Worked NAV-averaging table across volatile months |
| `/why-your-brain-is-your-biggest-investment-enemy` | Keeper in `vercel.json` | Behavioural biases checklist (loss aversion, recency bias) |
| `/got-first-salary-investing-guide-india` | Keeper in `vercel.json` | First-salary 50/30/20 + emergency fund + SIP starter checklist |
| `/sip-mistakes-to-avoid`, `/5-common-sip-mistakes-to-avoid` | Keeper in `vercel.json` | Common SIP pitfalls (stopping in crashes, ignoring step-up, wrong date) |
| `/how-to-invest-your-first-1000...` | Keeper in `vercel.json` | Micro-SIP ₹1,000/month starter allocation example |
