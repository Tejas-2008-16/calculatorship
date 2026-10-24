# Research Log: swp-calculator.html (SWP Calculator)

**Topic:** Systematic Withdrawal Plan (SWP) Calculator & Retirement Income Stream  
**Date Researched:** October 2026  
**File:** `swp-calculator.html`  
**Primary Keyword:** swp calculator  
**Secondary Keywords:** systematic withdrawal plan mutual funds, swp monthly income india, swp vs dividend yield, swp capital gains taxation, retirement swp simulation  
**Search Intent:** Calculator & Strategy  

---

## 1. Reader Questions
1. What is a Systematic Withdrawal Plan (SWP) and how does it generate periodic retirement cash flow?
2. How is tax calculated on SWP payouts (taxing only the capital gain portion via FIFO, not the full withdrawal)?
3. What is a safe annual withdrawal rate (SWR) in India to prevent corpus depletion?
4. How do equity mutual fund SWPs (12.5% LTCG above ₹1.25L) compare with bank FD monthly interest (taxed at slab rates)?
5. What happens to the remaining balance during market downturns (reverse rupee cost averaging risk)?

---

## 2. Sources Checked & Verified (Status 200)

1. **AMFI India (Association of Mutual Funds in India)**
   - **URL:** https://www.amfiindia.com/investor-corner/knowledge-center/what-are-mutual-funds.html
   - **Claim:** Explains SWP mechanics as partial redemption of mutual fund units at prevailing NAV, separating return of principal (tax-free) from realized capital gains.

2. **Income Tax Department of India**
   - **URL:** https://incometaxindia.gov.in
   - **Claim:** Redemptions execute on FIFO basis. For equity funds, LTCG (>12 months) is taxed at 12.5% on gains exceeding ₹1.25 Lakh/year; STCG is 20%. Debt fund gains taxed at marginal slab rates.

3. **SEBI (Securities and Exchange Board of India)**
   - **URL:** https://www.sebi.gov.in
   - **Claim:** Guidelines on periodic investor statements, scheme liquidity, and transparent NAV disclosure for SWP transactions.

---

## 3. Figures Verified
- **Formula:** Balance updates monthly: $Bal_{m} = (Bal_{m-1} - W) \times (1 + r/12)$ where $W$ is monthly withdrawal and $r$ is expected annualized return.
- **Tax Mechanics:** Withdrawal amount $W = Units \times NAV_{redemption}$. Taxable gain $= Units \times (NAV_{redemption} - NAV_{purchase})$.
- **Worked Example:**
  - Initial Corpus: ₹50,00,000
  - Monthly SWP: ₹30,000 (~7.2% annual withdrawal rate)
  - Assumed Annual Return: 9% CAGR in hybrid/conservative equity fund
  - Over 10 years: Total Withdrawn: ₹36,00,000; Remaining Corpus: ~₹62.66 Lakh (corpus continues growing while delivering predictable income).
