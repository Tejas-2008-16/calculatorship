# PHASE 10.8 — AMFI SOURCE CORRECTION REPORT

**Date:** 2026-11-29  

---

## Summary of Corrections
1. **`direct-vs-regular-mutual-funds.html` (L301):** Replaced general `https://www.amfiindia.com/mutual-fund` link and `"AMFI Guidelines on Commission Disclosures & Total Expense Ratios (TER)"` text with verified **`https://www.amfiindia.com/investor/knowledge-center-info?zoneName=expenseRatio`** (`HTTP 200`) and anchor `"AMFI Knowledge Center — Total Expense Ratio (TER)"` (verified content defines TER as a percentage of daily average NAV).
2. **`elss-tax-saving.html` (L286):** Replaced general `https://www.amfiindia.com/mutual-fund` link and `"ELSS Performance & Historical Lock-in Data"` text with verified **`https://www.amfiindia.com/investor/knowledge-center-info?zoneName=CategorizationOfMutualFundSchemes`** (`HTTP 200`) and anchor `"AMFI Knowledge Center — Categorization of Mutual Fund Schemes (ELSS)"` (verified content states ELSS invests >= 80% in stocks and has a 3-year lock-in period).
3. **Anchor & Claim Alignment on 6 Calculator Pages (`budget-planner.html`, `goal.html`, `index.html`, `lumpsum.html`, `step-up.html`, `swp-calculator.html`):** Preserved `https://www.amfiindia.com/mutual-fund` (`HTTP 200`) and updated anchor text from `"AMFI Knowledge Centre: ... (verified ...)"` to **`"AMFI Mutual Fund & SIP Overview"`**, removing implied formula-verification or NACH-limit claims. (`swp-calculator.html` L176 JSON-LD `citation` remains `https://www.amfiindia.com/mutual-fund`.)
