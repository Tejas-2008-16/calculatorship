# Research: SIP vs Lumpsum Investment (Mathematical Truth Across Market Cycles)

**Topic:** Systematic Investment Plan (SIP) vs One-Time Lumpsum Investing in Indian Mutual Funds  
**Audience:** Indian retail investors deploying regular salary savings or windfall capital (bonuses, sales proceeds).  
**System Clock / Review Date:** 24 November 2026  
**Author:** Tejas Waghmare, Founder & Creator of Calculatorship

---

## 1. Core Principles & Mathematical Truths
- **Rupee Cost Averaging:**
  - SIP automatically purchases more fund units when prices/NAVs fall and fewer units when prices rise.
  - Mitigates behavioral timing errors and dampens portfolio volatility in sideways, choppy, or bear markets.
- **Time in the Market vs Timing the Market:**
  - Historically, equity indices (such as Nifty 50 and BSE Sensex) rise in approximately 68%–72% of rolling 1-year periods.
  - In a sustained bull run, lumpsum investing beats SIP because 100% of the principal starts compounding from Day 1, whereas cash waiting for SIP installments experiences cash drag.
- **The Systematic Transfer Plan (STP) Bridge:**
  - For large windfall capital, parking 100% in a low-risk Liquid or Arbitrage Fund and establishing a 6–12 month STP into equity balances immediate capital preservation with phased equity exposure.
- **Taxation & Redemption Asymmetry (Section 112A):**
  - Lumpsum investments possess a single purchase date; the entire holding qualifies for Section 112A LTCG (12.5% on gains $>₹1.25\text{ Lakh}$) after 365 days.
  - In contrast, every monthly SIP installment has an independent 1-year holding clock. Units redeemed before completing 365 days from their specific purchase date are taxed as STCG under Section 111A at 20.0%.

---

## 2. Mathematical Worked Model Across Cycles (Verified with Python)
- **Deployment Capital:** ₹1,20,000 deployed over 12 months.
- **Cycle 1: Volatile / V-Shaped Market Cycle**
  - Monthly NAV trajectory: 100, 92, 85, 80, 75, 78, 84, 90, 95, 98, 102, 105.
  - **Lumpsum (Month 1 @ NAV 100):**
    - Units: 1,200.00
    - Value at Month 12: $1,200 \times 105 = \mathbf{₹1,26,000.00}$ (+5.00% return).
  - **SIP (₹10,000/mo across 12 months):**
    - Total Units Accumulated: **1,343.62 units**
    - Value at Month 12: $1,343.62 \times 105 = \mathbf{₹1,41,080.22}$ (+17.57% return).
    - **SIP Advantage:** +₹15,080.22 (+12.57 percentage points higher return due to aggressive unit accumulation at bottom NAV 75–80).
