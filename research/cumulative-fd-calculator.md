# Primary Source Research: Cumulative FD Calculator (`/cumulative-fd-calculator`)

- **Topic:** Cumulative Fixed Deposit Compounding Calculator, Monthly/Quarterly Interest Payout Mode, Pre-Computed Deposit Amount Table, & Section 194A TDS Limits
- **Applicable Financial Year:** FY 2026-27 (AY 2027-28)
- **Verified Date:** 26 November 2026

## Primary Official Sources

1. **Reserve Bank of India (RBI) Master Direction — Interest Rate on Deposits (`rbi.org.in`):**
   - Scheduled commercial bank cumulative term deposits compound interest **quarterly** (`n = 4` compounding periods per year).
   - Standard Cumulative Maturity Formula:
     - `A = P * (1 + r / (100 * k))^(k * T)` where `k = 4` (quarterly default), or selectable `k = 1` (annual), `k = 2` (half-yearly), `k = 12` (monthly), and exact tenure `T = years + months/12 + days/365`.
   - **Non-Cumulative Quarterly Payout:** `QuarterInterest = P * (r / 400)` paid out every quarter; maturity equals principal `P`.
   - **Non-Cumulative Monthly Payout (Standard Indian Bank Discounted Monthly Yield):** Because quoted FD interest is quarterly-compounded, banks discount advance monthly payouts so quarterly value remains equivalent:
     - `monthly_effective_rate = (1 + r / 400)^(1/3) - 1`
     - `MonthlyInterest = P * monthly_effective_rate` (note: simple `P * r / 1200` is ~0.58% higher nominal before discounting, clearly explained in guide prose).
   - Standard Senior Citizen Rate Premium: Banks commonly add `+0.25%` to `+0.50%` (e.g. default senior toggle `+0.50%`) above general card rates.

2. **Income Tax Department — Section 194A / Income-tax Act 2025 Section 393 Bank Interest TDS (`incometaxindia.gov.in`):**
   - Effective **1 April 2025** (applicable throughout **FY 2025-26 and FY 2026-27**): TDS at **10%** (with valid PAN; 20% u/s 206AA without PAN) applies if aggregate FD/RD interest paid/credited by a bank exceeds:
     - **₹50,000** in a financial year for general depositors (< 60 years)
     - **₹1,00,000** in a financial year for senior citizens (60+ years)
   - Eligible taxpayers whose total tax liability is zero can submit **Form 15G** (below 60) or **Form 15H** (60+ senior citizens) at the beginning of the FY to prevent TDS deduction.

3. **Deposit Insurance and Credit Guarantee Corporation (`dicgc.org.in`):**
   - Deposits (principal + accrued interest combined) in scheduled commercial banks are insured up to **₹5,00,000 per depositor per bank**.

## Worked Reference Calculations (Verified in Python & JS)

### Direct Answer Highlight: Monthly Interest on a ₹4,00,000 FD
- At **6.50% p.a.**: Bank discounted monthly payout = **₹2,155/month** (simple nominal = ₹2,167/month; cumulative 5-yr maturity = ₹5,52,168).
- At **7.00% p.a.**: Bank discounted monthly payout = **₹2,320/month** (simple nominal = ₹2,333/month; cumulative 5-yr maturity = ₹5,65,911).
- At **7.50% p.a.**: Bank discounted monthly payout = **₹2,484/month** (simple nominal = ₹2,500/month; cumulative 5-yr maturity = ₹5,79,979).

### Pre-Computed Cumulative FD Table (Standard Quarterly Compounding `A = P * (1 + r/400)^(4*t)`)
Deposits covered: `₹50,000`, `₹1,00,000`, `₹2,00,000`, `₹3,00,000`, `₹4,00,000`, `₹5,00,000`, `₹10,00,000`, `₹25,00,000`, `₹1,00,00,000` across `6.50%`, `7.00%`, and `7.50%` over `1, 3, and 5 years` (generated programmatically via verified shared helper & written verbatim to HTML table).
