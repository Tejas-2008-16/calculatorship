# Research Log: Form 26AS vs AIS vs TIS Reconciliation Guide
**Topic:** Reconciling Form 26AS, Annual Information Statement (AIS), and Taxpayer Information Summary (TIS) for Income Tax Filing
**Target File:** `form-26as-vs-ais-vs-tis-guide.html`
**Date of Research:** October 2026

---

### 1. Conceptual Framework & Core Differences
1. **Form 26AS (Tax Credit Ledger):**
   - Statutory backing under Section 203AA of the Income Tax Act, 1961.
   - Hosted via the TRACES portal (TDS Reconciliation Analysis and Correction Enabling System).
   - Serves as the authoritative legal statement for claiming tax credit: TDS, TCS, Advance Tax, Self-Assessment Tax, and income tax refunds.
2. **AIS (Annual Information Statement):**
   - Introduced under Section 285BB and Rule 114-I of the Income Tax Rules, 1962.
   - 360-degree transaction log tracking all financial activities reported by banks, brokers, registrars, and asset managers under SFT (Specified Financial Transactions).
   - Captures incomes even where no TDS was deducted (e.g. savings interest, stock/mutual fund sales, dividends, foreign remittances).
   - Allows direct digital feedback submission for incorrect, duplicate, or misattributed transactions.
3. **TIS (Taxpayer Information Summary):**
   - Aggregated, category-wise executive summary derived directly from the AIS dataset.
   - Displays both "Reported Value" and "Processed/Accepted Value" (adjusted for deduplication and taxpayer feedback).
   - Directly feeds the pre-filled fields in ITR-1, ITR-2, and ITR-3.

---

### 2. Reconciliation Protocol Before Filing ITR
- **TDS/TCS Matching:** Cross-verify Form 16 / Form 16A TDS figures against Form 26AS. If TDS does not reflect in 26AS, the Income Tax Department's CPC portal will deny tax credit.
- **Untaxed Income Reporting:** Review AIS Part B for savings account interest (eligible for deduction under 80TTA/80TTB) and dividend income.
- **Discrepancy Rectification:** If AIS displays transactions that belong to a joint holder, another PAN, or are duplicated, submit online feedback on the AIS portal (*Information is not fully correct / Information relates to other PAN*) prior to submitting the ITR.
