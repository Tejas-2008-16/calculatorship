# Research: Retirement Planning in India (30x Corpus, Inflation Math & FIRE Guide)

**Topic:** Scientific Retirement Planning, Corpus Calculation & Post-Retirement Asset Allocation in India  
**Audience:** Indian salaried earners and young investors planning long-term retirement and financial independence.  
**System Clock / Review Date:** 24 November 2026  
**Author:** Tejas Waghmare, Founder & Creator of Calculatorship

---

## 1. Core Principles & Statutory Benchmarks
- **The Indian Retirement Dilemma:** India lacks a universal social security safety net. Retirees depend exclusively on personal savings, EPF, NPS, and investments.
- **The 30x Rule (Safe Withdrawal Rate):**
  - Requires accumulating 30 times your estimated annual living expenses at retirement.
  - Corresponds to an initial Safe Withdrawal Rate (SWR) of 3.33% (more conservative and suitable for India's 6% inflation compared to the US 4% Trinity Study rule).
- **Inflation Reality:**
  - Official MoSPI CPI general headline inflation averages ~5.0%–5.5%, but retiree-specific expenses (healthcare at 10%–12%, food and care at 7%–8%) necessitate modeling a minimum **6.0% blended long-term annual inflation rate**.
  - At 6.0% inflation, living costs double every 12 years (Rule of 72: $72 / 6 = 12$).

---

## 2. Mathematical Worked Model (Verified with Python)
- **Profile:** 30-year-old earner planning retirement at age 60 (30 years investment accumulation phase).
- **Current Living Expenses:** ₹50,000/month = ₹6,00,000/year.
- **Future Expense at Age 60:**
  $$E_{60} = ₹6,00,000 \times (1 + 0.06)^{30} = ₹6,00,000 \times 5.74349 = \mathbf{₹34,46,094.70/\text{year}} \quad (\approx ₹2,87,174.56/\text{month})$$
- **30x Retirement Corpus Target:**
  $$\text{Corpus} = 30 \times ₹34,46,094.70 = \mathbf{₹10,33,82,841.11} \quad (\approx \mathbf{₹10.34\text{ Crore}})$$
- **Accumulation SIP Required:**
  - Assuming a diversified equity index/mutual fund portfolio compounding at 12.0% CAGR over 30 years:
  - Monthly advance SIP required = **₹29,287.64/month**.
  - Total invested over 30 years = ₹1,05,43,550.
  - Wealth gained through compounding = ₹9,28,39,291 (~90% of corpus is pure compound growth).

---

## 3. Post-Retirement Asset Allocation: The 3-Bucket Strategy
1. **Bucket 1 (Immediate Cashflow, Years 1–3):**
   - High-liquidity instruments: Bank FDs, Liquid Mutual Funds, High-yield savings accounts.
   - Purpose: Provide 100% predictable monthly income without equity market volatility.
2. **Bucket 2 (Capital Preservation & Guaranteed Income, Years 4–7):**
   - Sovereign income schemes: Senior Citizen Savings Scheme (SCSS @ 8.2%), Post Office Monthly Income Scheme (POMIS @ 7.4%), Corporate NPS Annuity, RBI Floating Rate Savings Bonds.
   - Purpose: Replenish Bucket 1 periodically while generating stable quarterly/monthly cash flow.
3. **Bucket 3 (Long-Term Growth & Inflation Defense, Years 8+):**
   - Diversified Equity Index Funds, Multi-Asset Funds, Sovereign Gold Bonds / Gold ETFs.
   - Purpose: Outpace 6% inflation over 15–30 years of retired life, eliminating longevity risk.
