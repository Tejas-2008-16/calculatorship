# Research: Treasury Bills (T-Bills) India Guide (91, 182 & 364-Day)

**Topic:** Government of India Treasury Bills (T-Bills) Auctions, Yields & Retail Direct Mechanics  
**Audience:** Indian retail and corporate investors seeking zero credit default risk sovereign debt parking.  
**System Clock / Review Date:** 24 November 2026  
**Author:** Tejas Waghmare, Founder & Creator of Calculatorship

---

## 1. Statutory Framework & Primary Sources
- **Issuing Authority:** Reserve Bank of India (RBI) on behalf of the Government of India.
- **Tenures & Issuance Frequency:**
  - **91-Day T-Bills:** Auctioned weekly every Wednesday.
  - **182-Day T-Bills:** Auctioned weekly every Wednesday.
  - **364-Day T-Bills:** Auctioned weekly every Wednesday.
- **Discount Pricing Mechanics:**
  - Issued at a discount to Face Value (₹100) and redeemed at par (₹100) upon maturity.
  - Zero coupon payments (the entire return is the discount realized at maturity).
- **Statutory Yield Formula (RBI Money Market Convention):**
  $$Y = \left(\frac{F - P}{P}\right) \times \left(\frac{365}{D}\right) \times 100$$
  - $F$ = Face value (₹100.00)
  - $P$ = Discounted issue/purchase price
  - $D$ = Tenure in days (91, 182, or 364 days).
- **Safety & Sovereign Status:**
  - Backed by the sovereign Government of India; zero credit default risk.
- **Tax Treatment:**
  - The discount earned is classified as **Short-Term Capital Gains (STCG)** under Section 2(42A) of the Income-tax Act, 1961, taxed at the investor's applicable slab rates.
  - **Zero TDS:** No tax is deducted at source by the RBI or primary dealers upon maturity.

---

## 2. Mathematical Worked Example (Verified with Python)
- **Setup:** 91-Day T-Bill purchased on RBI Retail Direct with Face Value ₹100 at issue price ₹98.35.
- **Discount:** $₹100 - ₹98.35 = ₹1.65$.
- **Annualized Yield ($Y$):**
  $$Y = \left(\frac{1.65}{98.35}\right) \times \left(\frac{365}{91}\right) \times 100 = 0.0167768 \times 4.010989 \times 100 = \mathbf{6.729\%}$$
- **Rupee Cashflow on ₹10,00,000 Investment (10,000 units):**
  - Purchase Outflow: ₹9,83,500.00
  - Maturity Inflow in 91 Days: ₹10,00,000.00
  - Gross Gain: ₹16,500.00
  - Tax Liability in 30% Slab (+4% cess = 31.2%): $₹16,500 \times 0.312 = \mathbf{₹5,148.00}$
  - Net In-Hand Gain: **₹11,352.00**
