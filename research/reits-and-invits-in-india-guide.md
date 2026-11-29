# Research: REITs and InvITs in India (Yield, Lot Size & Distribution Tax)

**Topic:** Real Estate Investment Trusts (REITs) and Infrastructure Investment Trusts (InvITs) in India  
**Audience:** Indian income-seeking investors, dividend allocators, and commercial real estate investors.  
**System Clock / Review Date:** 24 November 2026  
**Author:** Tejas Waghmare, Founder & Creator of Calculatorship

---

## 1. Statutory Framework & Primary Sources
- **Governing Body:** Securities and Exchange Board of India (SEBI) Real Estate Investment Trusts Regulations, 2014 & Infrastructure Investment Trusts Regulations, 2014.
- **Trading Lot Size:** Reduced to **1 unit** on stock exchanges (NSE/BSE), making commercial real estate accessible for retail investors.
- **Mandatory Cash Distribution:**
  - REITs and InvITs must distribute at least **90% of Net Distributable Cash Flows (NDCF)** to unitholders at least once every six months (most listed trusts distribute quarterly).
- **Taxation of Distributions (Finance Act 2023 amendment under Section 56(2)(xii)):**
  1. **Interest Component:** Taxable at the unitholder's applicable income tax slab rates.
  2. **Dividend Component:** 100% tax-free if the Special Purpose Vehicle (SPV) opted for the Old Corporate Tax Regime; taxable at slab rates if the SPV opted for the concessional 22% regime under Section 115BAA.
  3. **Rental Income:** Taxable at unitholder's applicable income tax slab rates.
  4. **Repayment of Debt / Capital Reduction:** Governed by Section 56(2)(xii); distributions exceeding the issue price are taxable as income from other sources.
- **Capital Gains on Sale of Listed Units (Budget 2024 Amendment):**
  - **LTCG (Holding Period > 12 Months):** Taxed at **12.50%** on cumulative capital gains exceeding **₹1,25,000** per financial year.
  - **STCG (Holding Period $\le$ 12 Months):** Taxed at **20.00%** under Section 111A.

---

## 2. Mathematical Capital Gains Example (Verified with Python)
- **Profile:** Investor sells listed REIT units after 14 months with a net capital gain of ₹2,00,000 ($P = ₹2,00,000$).
- **Holding Period:** 14 months (>12 months $\rightarrow$ LTCG).
- **Statutory Exemption:** ₹1,25,000 under Section 112A.
- **Taxable Gain:** $₹2,00,000 - ₹1,25,000 = \mathbf{₹75,000.00}$.
- **Tax Payable (12.5% + 4% Cess = 13.0%):**
  $$\text{Tax} = ₹75,000 \times 13.0\% = \mathbf{₹9,750.00}$$
