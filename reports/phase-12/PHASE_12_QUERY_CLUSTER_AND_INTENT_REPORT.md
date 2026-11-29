# Phase 12 Query Cluster and Search Intent Report

**Source:** `Queries.csv` (`1,000` query rows from `https___www.calculatorship.in_-Performance-on-Search-2026-11-26.zip`)

---

## 1. Topic Cluster Summary

| Query Cluster | Query Count | Total Impressions | Clicks | Primary Target Page(s) |
|---|---:|---:|---:|---|
| 1. Nifty 50 Index Funds | 41 | 907 | 0 | `/nifty-50-index-fund-guide-india`, `/index-funds-vs-nifty50-etf-india` |
| 2. Lumpsum Investment & Calculators | 93 | 1,394 | 0 | `/lumpsum`, `/sip-vs-lumpsum` |
| 3. Financial Goal Planning | 28 | 505 | 0 | `/goal` |
| 4. Flexi-Cap Mutual Funds | 15 | 373 | 0 | `/mutual-fund-categories-guide` |
| 5. Dividend Income Taxation | 19 | 326 | 0 | `/dividend-income-tax-india-guide` |
| 6. Section 80C Deductions | 34 | 334 | 0 | `/80c-deductions-guide`, `/elss-tax-saving` |
| 7. FD vs Mutual Funds & FD Calc | 101 | 718 | 1 | `/fd-calculator`, `/fd-vs-mutual-funds-india`, `/cumulative-fd-calculator` |
| 8. SIP Planning & Missed SIP | 99 | 574 | 1 | `/`, `/what-happens-if-you-miss-sip-payment`, `/how-to-start-your-first-sip-step-by-step` |
| 9. Gold & SGB | 58 | 387 | 1 | `/sovereign-gold-bond-sgb-guide-india`, `/how-gold-price-is-decided-in-india-guide`, `/sgb-calculator` |
| 10. Budget & EMI & Tax | 116 | 671 | 2 | `/budget-planner`, `/emi-calculator`, `/income-tax-calculator` |
| Other / Long-Tail | 396 | 2,420 | 9 | Various specialized calculators & guides |

---

## 2. Intent Mismatches & CTR Opportunities Identified

1. **Nifty 50 Index Fund Intent (`907` cluster impr, `1,077` page impr, `1` click):**
   - Users search `"nifty 50 index fund"` and `"what is nifty 50 index fund"`.
   - Previous `<title>` (`Nifty 50 Index Fund Guide (FY 2026-27): Costs & Math`) was too narrow/technical for informational CTR and had a broken copy-pasted JSON-LD `Article` pointing to `/80c-deductions-guide`.
   - **Action Taken:** Updated `<title>` to `Nifty 50 Index Fund India: What It Is, TER & SIP Returns`, fixed JSON-LD `headline` + `mainEntityOfPage`, and added a sidebar link to `/lumpsum`.
2. **Dividend Taxation Intent (`326` cluster impr, `413` page impr):**
   - Users check TDS thresholds on dividends. Page had an outdated `₹5,000` TDS threshold (prior to Finance Act, 2025) and `FY 2024-25 Slab Rates` label.
   - **Action Taken:** Updated all references to `₹10,000` (w.e.f. 1 April 2025 / FY 2025-26 onwards under Finance Act, 2025 amending Sections 194 & 194K) while noting the prior `₹5,000` rule.
3. **Flexi-Cap Coverage (`373` cluster impr):**
   - `mutual-fund-categories-guide.html` already covers `flexi-cap` (`11` mentions) cleanly; fixed its copy-pasted JSON-LD `Article` pointing to `/80c-deductions-guide`.
4. **SGB & Gold Intent (`387` cluster impr):**
   - `sovereign-gold-bond-sgb-guide-india.html` lacked a direct sidebar CTA to `/sgb-calculator` and had a copy-pasted JSON-LD `Article` pointing to `/80c-deductions-guide`. Fixed both.
