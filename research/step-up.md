# Research Log: step-up.html (Step-Up SIP Calculator)

**Topic:** Step-Up (Top-Up) SIP Calculator & Annual Increment Wealth Simulation  
**Date Researched:** October 2026  
**File:** `step-up.html`  
**Primary Keyword:** step up sip calculator  
**Secondary Keywords:** top up sip calculator, annual increase sip, step up vs regular sip returns, step up sip formula  
**Search Intent:** Calculator & Strategy  

---

## 1. Reader Questions
1. What is a Step-Up (Top-Up) SIP and how does annual contribution increment work?
2. How does an annual 5% to 15% increase in monthly SIP amount impact terminal wealth compared to a flat SIP?
3. What is the mathematical formulation behind step-up compounding summation?
4. How are capital gains on step-up SIPs taxed under FIFO equity rules (Section 112A / 111A)?
5. When should an investor step up their SIP (e.g. matching annual salary increments)?

---

## 2. Sources Checked & Verified (Status 200)

1. **AMFI India (Association of Mutual Funds in India)**
   - **URL:** https://www.amfiindia.com/investor-corner/knowledge-center/what-are-mutual-funds.html
   - **Claim:** Top-Up SIP features enable automatic escalation of investment amounts in synchronisation with rising income, beating lifestyle inflation.

2. **Income Tax Department of India**
   - **URL:** https://incometaxindia.gov.in
   - **Claim:** FIFO (First-In, First-Out) rule governs units redeemed. Each stepped-up tranche has its own 12-month qualification clock for 12.5% LTCG above ₹1.25 Lakh.

3. **SEBI (Securities and Exchange Board of India)**
   - **URL:** https://www.sebi.gov.in
   - **Claim:** Mandates transparency in scheme disclosures, NAV determination, and SIP mandate registrations via OTM (One-Time Mandate).

---

## 3. Figures Verified
- **Formula:** $FV = \sum_{m=1}^{n} \left[ SIP_m \times (1 + r)^{n - m + 1} \right]$ where $SIP_m = P \times (1 + g)^{\text{floor}((m-1)/12)}$.
- **Worked Comparative Example:**
  - Base: ₹10,000/month, 12% return, 15 years:
    - Flat SIP Corpus: ~₹50.46 Lakh (Invested ₹18 Lakh)
    - 10% Annual Step-Up Corpus: ~₹88.58 Lakh (Invested ₹38.13 Lakh)
    - Additional Wealth Created: Over ₹38 Lakh in extra accumulated value.
