# Research: Tax on US Stocks in India (Schedule FA, 24-Month LTCG & Form 67)

**Topic:** Indian Income Tax Rules, Reporting & Compliance for Foreign US Equity Investments (Direct Stocks, RSUs, ESPPs, US ETFs)  
**Audience:** Indian retail investors, software engineers receiving US tech RSUs, and global portfolio allocators.  
**System Clock / Review Date:** 24 November 2026  
**Author:** Tejas Waghmare, Founder & Creator of Calculatorship

---

## 1. Statutory Framework & Primary Sources
- **Tax Classification:** Foreign equity shares are classified as **unlisted shares** under the Income-tax Act, 1961.
- **Holding Period & Capital Gains (Budget 2024 Amendment):**
  - **Long-Term Capital Gains (LTCG):** Holding period **exceeding 24 months** (reduced from 36 months by Finance (No. 2) Act, 2024).
    - Tax Rate: Flat **12.50% without indexation** under Section 112 (+ applicable surcharge and 4% cess = 13.0% effective).
    - Note: The ₹1.25 Lakh annual LTCG exemption does NOT apply (that applies only to domestic listed equity under Section 112A).
  - **Short-Term Capital Gains (STCG):** Holding period of **24 months or less**.
    - Tax Rate: Taxed at normal applicable income tax slab rates (up to 30% + cess = 31.2%).
- **US Dividend Withholding & Foreign Tax Credit (FTC):**
  - US IRS deducts 25% withholding tax under Article 10 of the India-US Double Taxation Avoidance Agreement (DTAA) with valid Form W-8BEN.
  - Indian tax residents are taxed on foreign dividend income at normal slab rates, but can claim credit for US withholding taxes by filing **Form 67** on or before the due date for filing the ITR.
- **Mandatory Disclosure in Schedule FA (Foreign Assets):**
  - Mandatory in ITR-2 or ITR-3 for any resident owning any foreign asset (even a single fractional share).
  - Uses the calendar year accounting period (1 January to 31 December).
  - **Black Money Act, 2015 Penalties:** Non-disclosure or inaccurate disclosure in Schedule FA attracts a flat penalty of **₹10,00,000 (₹10 Lakhs)** under Section 43 of the Black Money Act, 2015. (Finance Act 2024 provided relief for minor non-reporting where aggregate foreign assets do not exceed ₹20 Lakh).

---

## 2. Mathematical Worked Scenario (Verified with Python)
- **Profile:** Indian resident in the 30% slab (+4% cess = 31.2%) selling US tech stocks with a capital gain of ₹5,00,000 ($P = ₹5,00,000$).
- **Scenario A: Held for >24 Months (LTCG @ 12.5% + Cess):**
  $$\text{LTCG Tax} = ₹5,00,000 \times 13.0\% = \mathbf{₹65,000.00}$$
- **Scenario B: Held for $\le$ 24 Months (STCG @ 31.2% Slab Rate):**
  $$\text{STCG Tax} = ₹5,00,000 \times 31.2\% = \mathbf{₹1,56,000.00}$$
- **LTCG Tax Savings:** Holding past 24 months saves **₹91,000.00** on a ₹5 Lakh capital gain.
