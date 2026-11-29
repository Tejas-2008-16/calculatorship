# Research Log: recurring-deposit-rd-calculator-guide-india.html (RD Calculator India)

**Topic:** Recurring Deposit (RD) Compounding Methodology, Quarterly Compounding Formula, Bank vs Post Office Rates & Taxability  
**Date Researched:** 23 November 2026 (System Clock)  
**File:** `recurring-deposit-rd-calculator-guide-india.html`  
**Primary Keyword:** rd calculator india  
**Secondary Keywords:** recurring deposit maturity formula, post office rd interest rate, quarterly compounding rd calculator, sbi rd calculator, rd interest tax tds section 194a  
**Search Intent:** Tool / Safe Deposit & Fixed Income Planning  

---

## 1. Reader Questions
1. How does the Indian banking system compound recurring deposits (Quarterly compounding of monthly installments)?
2. What is the exact formula for RD maturity value:
   $$M = \sum_{k=1}^{n} P \times \left(1 + \frac{r}{400}\right)^{\frac{n - k + 1}{3}}$$
3. What are the key differences between commercial bank RDs (tenures from 6 months to 10 years) and Post Office RDs (fixed 5-year tenure)?
4. How is RD interest taxed under Section 56 of the Income-tax Act, and when does Section 194A TDS kick in (₹40,000 for general citizens, ₹50,000 for senior citizens under Section 80TTB)?
5. What are the penalties for missed installments or premature liquidation?

---

## 2. Sources Checked & Verified (Status 200)

1. **Reserve Bank of India (RBI)**
   - **URL:** https://www.rbi.org.in
   - **Provisions:** Master Direction – Reserve Bank of India (Interest Rate on Deposits) Directions; Mandates quarterly compounding intervals for term deposits.

2. **Department of Posts, Ministry of Communications (India Post)**
   - **URL:** https://www.indiapost.gov.in
   - **Provisions:** National Savings Recurring Deposit Account (5-Year RD Scheme) rules and sovereign interest rate notifications (currently 6.7% p.a. quarterly compounded).

3. **Income Tax Department of India**
   - **URL:** https://incometaxindia.gov.in
   - **Provisions:** Section 194A (TDS on interest other than "Interest on securities"); Section 80TTB deduction for senior citizens up to ₹50,000.

---

## 3. Verified Calculations & Worked Examples
- **Example 1: ₹5,000 Monthly RD for 5 Years (60 Months) at 6.70% p.a. Quarterly Compounded**
  - Monthly Deposit $P = ₹5,000$, Annual Rate $r = 6.70\%$, Quarters per year = 4 ($r_{\text{quarter}} = 6.70 / 400 = 0.01675$)
  - Total Invested: $5,000 \times 60 = ₹3,00,000$
  - Maturity Value: $\sum_{k=1}^{60} 5,000 \times (1 + 0.01675)^{(61 - k)/3} = ₹3,56,829$
  - Total Interest Earned: $₹3,56,829 - ₹3,00,000 = ₹56,829$
- **Example 2: ₹10,000 Monthly Bank RD for 1 Year (12 Months) at 7.00% p.a.**
  - Total Invested: $10,000 \times 12 = ₹1,20,000$
  - Maturity Value: $\sum_{k=1}^{12} 10,000 \times (1 + 7/400)^{(13 - k)/3} = ₹1,24,620$
  - Total Interest: $₹4,620$
