# Research & Fact-Check: Form 26AS vs AIS vs TIS in India

**Target URL:** `/form-26as-vs-ais-vs-tis-guide`
**Primary Sources:**
- Income Tax Department e-Filing Portal (incometax.gov.in)
- Section 285BB of the Income Tax Act 1961 & Rule 114-I of Income-tax Rules 1962
- Central Board of Direct Taxes (CBDT) AIS User Manuals & Press Releases
- TRACES (TDS Reconciliation Analysis and Correction Enabling System)
- Research Date: 23 November 2026

## 1. Distinct Roles & Architectural Comparison

| Feature | Form 26AS (Tax Credit Statement) | Annual Information Statement (AIS) | Taxpayer Information Summary (TIS) |
|---|---|---|---|
| **Governing Section** | Section 203AA & Section 206CB | Section 285BB & Rule 114-I | Sub-component of AIS (Summary Layer) |
| **Portal Host** | TRACES Portal (tdscpc.gov.in) | Income Tax e-Filing Portal (incometax.gov.in) | Income Tax e-Filing Portal |
| **Scope of Data** | Strictly transactions where **TDS or TCS was actually deducted/deposited**, plus advance tax and self-assessment tax paid. | **All financial transactions** reported by reporting entities (SFT), regardless of whether TDS was deducted. | Aggregated category-wise summary of AIS data used for pre-filling ITR. |
| **Coverage** | Salary TDS, Bank Interest TDS, Property sale TDS, TCS. | 50+ categories: Stock trades, mutual fund investments/redemptions, dividends, foreign remittances, credit card spends >₹10L, real estate. | Single processed value per income category (e.g. Total Dividend, Total Capital Gains). |
| **Feedback Mechanism** | None. Must approach deductor to file TDS correction return. | **Active Online Feedback**: Accept, Deny, Duplicate, Transfer to Another PAN, or Modify Value. | Automatically updates Processed Value based on user feedback submitted in AIS. |

## 2. Pre-Filing Reconciliation Workflow
1. Download Form 26AS to confirm that all tax deducted by your employer (Part A) and banks/AMCs (Part A1) has been deposited into the central government account.
2. Download AIS to verify all financial activities (stock trades, dividends, bank savings interest).
3. Identify duplicates (e.g. SFT reporting stock sale and broker reporting same sale). Submit "Duplicate" feedback.
4. Verify that TIS processed values match your actual bank statements and broker capital gains statements before submitting ITR.

## 3. Official Source Links
- Income Tax Department Portal: https://www.incometax.gov.in
- TRACES Portal: https://www.tdscpc.gov.in
- CBDT AIS Guidance: https://www.incometaxindia.gov.in
