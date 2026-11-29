# DUPLICATE CONTENT MAP — Phase 2

**Audit Date:** 2026-11-29  
**Method:** Automated pairwise token Jaccard similarity across all 141 pages (`>= 0.38` threshold yielded **0** near-identical text duplicates) + manual topic-cluster inspection.

---

## 1. Previously Consolidated Pairs (Verified in `vercel.json`)

The repository's `vercel.json` (294 redirects) already handles legacy duplicate slugs (e.g., `/emergency-fund-guide` → `/emergency-fund-guide-india`, `/fd-vs-debt-fund` → `/fd-vs-debt-fund` / consolidated targets, `/how-to-read-a-mutual-fund-factsheet` → `/how-to-read-mutual-fund-factsheet`).

---

## 2. Active Topic Clusters & Overlap Assessment

| Cluster | Active Pages | Overlap Assessment | Recommendation |
|---|---|---|---|
| **SIP & Lumpsum** | `index.html` (SIP Calc), `step-up.html`, `lumpsum.html`, `sip-vs-lumpsum.html`, `how-to-start-your-first-sip-step-by-step.html`, `how-to-use-sip-calculator-complete-guide.html`, `what-happens-if-you-miss-sip-payment.html`, `sip-pause-vs-stop-mutual-fund.html`, `best-date-for-sip-in-india.html`, `sip-mistakes-to-avoid.html` | Distinct search intents (tool vs beginner onboarding vs calculator usage vs missed debit vs pause/stop vs date myth). `how-to-start-your-first-sip` and `how-to-use-sip-calculator` should stay clearly differentiated. | **Keep separate**; sharpen internal links and differentiate intros. |
| **Income Tax & Regimes** | `income-tax-calculator.html`, `old-vs-new-tax-regime.html`, `income-tax-slabs-india-2026.html`, `income-tax-act-2025-old-vs-new-section-mapping-guide.html` | Calculator tool vs regime decision guide vs FY 2026-27 slab reference vs 1961-to-2025 section mapping. | **Keep separate**; ensure consistent FY 2026-27 figures across all 4. |
| **PPF** | `ppf-calculator.html`, `ppf-rules-benefits-wealth-guide.html`, `ppf-vs-elss-vs-nps-india-2026.html` | Interactive calculator vs complete PPF scheme rules vs 3-way comparison. | **Keep separate**; cross-link bidirectionally. |
| **EPF** | `epf-calculator.html`, `epf-withdrawal-rules-25-percent-minimum-balance.html` | Interactive corpus calculator vs specific withdrawal rules. | **Keep separate**. |
| **NPS** | `nps-calculator.html`, `what-is-nps-national-pension-system-guide.html`, `nps-vs-mutual-funds.html`, `section-80ccd2-corporate-nps-guide.html`, `nps-vatsalya-scheme-complete-guide.html` | Distinct tools, beginner overview, comparison, corporate tax, and minor scheme. | **Keep separate**. |
| **HRA** | `hra-calculator.html`, `hra-exemption-calculation-india.html`, `hra-exemption-rent-paid-to-parents-india.html`, `section-80gg-rent-deduction-without-hra-guide.html` | Calculator vs general Sec 10(13A) rules vs parent-rent compliance vs non-salaried 80GG. | **Keep separate**; link `hra-exemption-calculation-india.html` prominently to `hra-calculator.html`. |
| **Home Loan & Prepayment** | `emi-calculator.html`, `home-loan-prepayment-vs-sip-strategy.html`, `home-loan-balance-transfer-guide-india.html`, `joint-home-loan-tax-benefits-india-guide.html`, `repo-rate-hike-home-loan-emi-impact-india.html` | Distinct tools & strategies. | **Keep separate**; fix Grade D risk phrasing in `emi-calculator.html` & `home-loan-prepayment-vs-sip-strategy.html`. |
| **Gratuity / SGB / CAGR / SWP** | Calculator + dedicated deep-dive guide pairs | Calculator pages focus on tool + worked formula; guides cover tax/legal/redemption edge cases. | **Keep separate**; preserve as supporting resources. |

**Conclusion:** No active page pairs require deletion or merging in Phase 3; focus should be on **rewriting Grade D claims, expanding Grade C hubs/articles, and upgrading Grade B pages**.
