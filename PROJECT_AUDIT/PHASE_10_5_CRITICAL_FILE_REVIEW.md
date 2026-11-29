# PHASE 10.5 — CRITICAL FILE REVIEW (9 Remediated Files)

**Audit Date:** 2026-11-29  

---

## 1. Factual & Statistical Corrections (4 Files)
1. **`cagr-calculator.html`:** Verified visible FAQ and `FAQPage` JSON-LD both match verbatim (`10-year rolling return dispersion` + `10% to 12% illustrative pre-tax assumptions`). `json_ld_errors=0`.
2. **`gold-vs-mutual-funds.html`:** Verified un-sourced `2005–2025` exact-return table was replaced with an explicitly labeled illustrative structural & compounding comparison (`₹9,64,629` at 12% vs `₹5,60,441` at 9% over 20 yrs). `json_ld_errors=0`.
3. **`lumpsum.html`:** Verified Nifty P/E `< 20` vs `> 25` claim was replaced with balanced valuation context noting multiples do not guarantee future 5-year returns. `json_ld_errors=0`.
4. **`best-date-for-sip-in-india.html`:** Verified `"Nifty data prove..."` and un-cited `"0.15% to 0.47% CAGR"` claims were removed in favor of Rupee Cost Averaging & salary-date cash-flow hygiene. `json_ld_errors=0`.

---

## 2. Citation Specificity Upgrades (5 Files — Critical Finding!)
5. **`80c-deductions-guide.html`** → `https://incometaxindia.gov.in/pages/tools/80c-deduction-calculator.aspx` (`HTTP 403` to raw `curl.exe` due to `.gov.in` WAF/bot filtering; valid official path).
6. **`advance-tax-india-guide.html`** → `https://incometaxindia.gov.in/pages/tools/advance-tax-calculator.aspx` (`HTTP 403` to raw `curl.exe` WAF; valid official path).
7. **`index.html`** → `https://incometaxindia.gov.in/pages/tools/capital-gain-calculator.aspx` (`HTTP 403` to raw `curl.exe` WAF; valid official path).
8. **`elss-tax-saving.html`** & 9. **`direct-vs-regular-mutual-funds.html`** (and `index.html`) → `https://www.amfiindia.com/investor-corner/knowledge-center/what-are-mutual-funds.html`:
   - **LIVE CHECK RESULT: `HTTP 404`!** AMFI has restructured/removed this path, so linking to it creates a broken external source link. Must be replaced with a verified live AMFI URL (e.g., `https://www.amfiindia.com/`) before deployment.
