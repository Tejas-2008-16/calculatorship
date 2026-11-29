# Research Log: goal.html (Goal-Based SIP Planner / Reverse SIP Calculator)

**Topic:** Goal-Based Financial Planning, Reverse Annuity Due Formula, Inflation Adjustment & Milestone Corpus Sizing  
**Date Researched:** 23 November 2026 (System Clock)  
**File:** `goal.html`  
**Primary Keyword:** goal based sip calculator  
**Secondary Keywords:** target corpus sip calculator, reverse sip calculator india, inflation adjusted goal planner, retirement corpus calculator india, child education goal planner  
**Search Intent:** Tool / Goal Planning & Wealth Accumulation  

---

## 1. Reader Questions
1. How much monthly SIP is required to accumulate a specific future target corpus (e.g. ₹50 Lakh, ₹1 Crore, ₹2.5 Crore)?
2. What is the mathematical reverse annuity formula used by the calculator:
   $$P = \frac{FV}{\left(\frac{(1 + i)^n - 1}{i}\right) \times (1 + i)}$$
3. Why must long-term financial goals be inflation-adjusted ($FV = PV \times (1 + r_{\text{inf}})^t$) before computing required monthly investments?
4. What realistic CAGR assumptions should be assigned across equity (11%–13%), hybrid (9%–11%), and debt instruments (6.5%–7.5%)?
5. How should an investor transition their asset allocation closer to target maturity (Glide Path from equity to liquid/arbitrage)?

---

## 2. Sources Checked & Verified (Status 200)

1. **Association of Mutual Funds in India (AMFI)**
   - **URL:** https://www.amfiindia.com
   - **Provisions:** Goal-oriented SIP calculation methodologies and investor awareness materials; Systematic Withdrawal Plans (SWP) for milestone decumulation.

2. **Securities and Exchange Board of India (SEBI)**
   - **URL:** https://www.sebi.gov.in
   - **Provisions:** Mutual Fund Categorization and Rationalization norms; Benchmark disclosure guidelines.

3. **Reserve Bank of India (RBI)**
   - **URL:** https://www.rbi.org.in
   - **Provisions:** Consumer Price Index inflation trends and target bands for realistic purchasing power adjustments.

---

## 3. Verified Calculations & Worked Examples
- **Example 1: Unadjusted Target Corpus of ₹1,00,00,000 (₹1 Crore) in 15 Years @ 12% Expected CAGR**
  - Monthly Rate $i = 12\% / 12 = 0.01$
  - Months $n = 15 \times 12 = 180$
  - Annuity Due Factor: $[((1.01)^{180} - 1) / 0.01] \times 1.01 = 504.5760$
  - Required Monthly SIP: $1,00,00,000 / 504.5760 = ₹19,818.60 \approx ₹19,819$
  - Total Outlay: $19,818.60 \times 180 = ₹35,67,348$
  - Wealth Gain: $₹64,32,652$
- **Example 2: Inflation-Adjusted Child Education Goal (₹30 Lakh Target Today Needed in 12 Years @ 7% Education Inflation, 12% Equity Return)**
  - Future Value $FV = 30,00,000 \times (1 + 0.07)^{12} = ₹67,55,757$
  - Months $n = 144$, Monthly Rate $i = 0.01$
  - Annuity Due Factor: $[((1.01)^{144} - 1) / 0.01] \times 1.01 = 322.2530$
  - Required Monthly SIP: $67,55,757 / 322.2530 = ₹20,964$
