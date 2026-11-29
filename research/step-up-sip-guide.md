# Primary Research: Step-Up (Top-Up) SIP Guide India

## 1. Mechanics of Step-Up SIP
- **Definition:** A Step-Up (or Top-Up) SIP is a Systematic Investment Plan where the monthly contribution increases periodically by a pre-determined percentage (e.g., 10%) or fixed rupee increment (e.g., ₹1,000) every year or half-year.
- **Economic Rationale:** Salaried employees in India receive annual increments ranging from 7% to 15%. Flat SIPs cause an investor's savings rate as a percentage of income to collapse over time, leaving long-term financial goals vulnerable to lifestyle creep and inflation.
- **Automation:** Supported across AMCs and RTA platforms (CAMS, KFintech, MF Central) and fintech platforms (Groww, Zerodha Coin, Kuvera, Angel One). Requires an adequate One-Time Mandate (OTM) limit at the investor's bank.

## 2. Multi-Decade Compounding Simulation (Code-Verified)
- **Parameters:** Starter monthly SIP = ₹10,000; Expected equity CAGR = 12% p.a. (0.01 monthly rate); Step-Up Rate = 10% annually.
- **Comparative Wealth Trajectory:**
  - **5 Years (60 Months):**
    - Flat SIP: Invested ₹6,00,000 $\rightarrow$ Final Corpus: **₹8,24,864**
    - 10% Step-Up: Invested ₹7,32,612 $\rightarrow$ Final Corpus: **₹9,84,570** (+₹1,59,707, 1.19x)
  - **10 Years (120 Months):**
    - Flat SIP: Invested ₹12,00,000 $\rightarrow$ Final Corpus: **₹23,23,391**
    - 10% Step-Up: Invested ₹19,12,491 $\rightarrow$ Final Corpus: **₹33,74,326** (+₹10,50,936, 1.45x)
  - **15 Years (180 Months):**
    - Flat SIP: Invested ₹18,00,000 $\rightarrow$ Final Corpus: **₹50,45,760**
    - 10% Step-Up: Invested ₹38,12,698 $\rightarrow$ Final Corpus: **₹86,83,849** (+₹36,38,089, 1.72x)
  - **20 Years (240 Months):**
    - Flat SIP: Invested ₹24,00,000 $\rightarrow$ Final Corpus: **₹99,91,479** (~₹1.00 Crore)
    - 10% Step-Up: Invested ₹68,73,000 $\rightarrow$ Final Corpus: **₹1,98,88,715** (~₹1.99 Crore, virtually 2.0x of Flat SIP!)
  - **25 Years (300 Months):**
    - Flat SIP: Invested ₹30,00,000 $\rightarrow$ Final Corpus: **₹1,89,76,351** (~₹1.90 Crore)
    - 10% Step-Up: Invested ₹1,18,01,647 $\rightarrow$ Final Corpus: **₹4,27,55,461** (~₹4.28 Crore, 2.25x of Flat SIP!)

## 3. Implementation Rules & Best Practices
- **Cap Limit Feature:** To prevent contributions from exceeding budget in later decades, investors can set a "Top-Up Cap" (e.g., stop stepping up when monthly installment hits ₹50,000).
- **Mandate Sizing:** The bank auto-debit mandate (e-NACH/OTM) should be configured for the maximum anticipated future monthly installment (e.g., ₹50,000 or ₹1,00,000) rather than the starter ₹10,000 to prevent debit rejections in Year 4 or 5.
- **Percentage vs Fixed Rupee:** Percentage step-up (10%) naturally scales with compound career growth; fixed step-up (₹1,000/yr) is ideal for tighter or predictable budgets.

## 4. Taxation Context (Post Finance (No. 2) Act 2024 & Income-tax Act 2025)
- Equity mutual funds held > 12 months: Long-Term Capital Gains (LTCG) taxed at **12.5%** for gains exceeding ₹1.25 Lakh per financial year.
- Held ≤ 12 months: Short-Term Capital Gains (STCG) taxed at **20%**.
- First-In, First-Out (FIFO) method applies on redemptions: each monthly installment carries its own independent acquisition date.

## 5. Primary Sources
1. AMFI India (Association of Mutual Funds in India) - Step-Up SIP Best Practices.
2. CAMS & KFintech RTA Investor Service Manuals for Systematic Transactions.
3. Income Tax Department of India - Capital Gains Provisions (Section 112A, Section 111A).
