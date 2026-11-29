# Research: FD vs Debt Mutual Funds India

**Topic:** Bank Fixed Deposits vs Debt Mutual Funds post-Section 50AA Finance Act 2023  
**Audience:** Indian retail and corporate investors deploying short-to-medium term debt capital.  
**System Clock / Review Date:** 24 November 2026  
**Author:** Tejas Waghmare, Founder & Creator of Calculatorship

---

## 1. Statutory Framework & Primary Sources
- **Section 50AA of the Income-tax Act, 1961 (inserted by Finance Act, 2023):**
  - Specified Mutual Funds: Mutual funds investing $\le 35\%$ in domestic equity shares (pure debt funds, money market funds, target maturity funds).
  - Capital gains arising from transfer or redemption of Specified Mutual Funds acquired on or after 1 April 2023 are deemed **Short-Term Capital Gains (STCG)**, taxed at applicable income tax slab rates, regardless of holding period (indexation benefits completely removed).
- **Core Structural Differences Remaining:**
  1. **Tax Deferral & Elimination of Annual TDS:**
     - Bank FD interest is taxed annually on an accrual basis with Section 194A TDS.
     - Debt Mutual Funds (growth option) incur tax **ONLY upon actual redemption**. Undisturbed compound growth of un-taxed profits creates a meaningful "deferral alpha".
  2. **Liquidity & Premature Penalty:**
     - Bank FDs impose a 0.50% to 1.00% premature withdrawal penalty and require breaking the entire fixed deposit (or sub-deposit).
     - Debt mutual funds allow redeeming exact fractional amounts (e.g. ₹25,000 from a ₹10 Lakh holding) with zero penalty after standard exit-load periods (usually nil or 1–7 days).
  3. **Safety & Institutional Guarantee:**
     - Bank FDs are insured up to **₹5,00,000 per bank** by the Deposit Insurance and Credit Guarantee Corporation (DICGC).
     - Debt funds carry market risk (interest rate duration risk and credit default risk) and have no government insurance.
  4. **Arbitrage Funds as a Tax-Efficient Proxy:**
     - Equity Arbitrage Funds maintain $\ge 65\%$ equity exposure (hedging equity with derivatives).
     - Taxed as equity: 20% STCG under Section 111A and 12.5% LTCG under Section 112A, delivering substantial tax savings over both Bank FDs and Debt Funds for 30% slab earners.

---

## 2. Mathematical Worked Comparison (Verified with Python)
- **Setup:** ₹10,00,000 capital invested for 3 years at 7.00% gross annual return by an investor in the 30% tax slab (+4% cess = 31.2%).
- **Option 1: Bank FD (Annual Accrual Tax @ 31.2%):**
  - Net annual return: $7.00\% \times (1 - 0.312) = 4.816\%$.
  - Value after 3 years: $10,00,000 \times (1 + 0.04816)^3 = \mathbf{₹11,51,549.86}$.
  - Total Net Gain: **₹1,51,549.86**.
- **Option 2: Debt Mutual Fund (Tax Deferred until Year 3 Redemption):**
  - Gross value before tax: $10,00,000 \times (1.07)^3 = \mathbf{₹12,25,043.00}$.
  - Gross Capital Gain: ₹2,25,043.00.
  - Tax on redemption (31.2%): $2,25,043.00 \times 0.312 = \mathbf{₹70,213.42}$.
  - Net In-Hand Value: $12,25,043.00 - 70,213.42 = \mathbf{₹11,54,829.58}$.
  - Total Net Gain: **₹1,54,829.58**.
- **Tax Deferral Alpha:** **+₹3,279.73 in extra cash** generated solely by deferring tax payments to the final year.
