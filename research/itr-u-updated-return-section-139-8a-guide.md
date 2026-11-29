# Research: ITR-U Updated Return Guide (Section 139(8A) & Section 140B)

**Topic:** Updated Income Tax Return (ITR-U) under Section 139(8A) of the Income-tax Act, 1961  
**Audience:** Indian taxpayers correcting omissions, undeclared income, or missed return filings.  
**System Clock / Review Date:** 24 November 2026  
**Author:** Tejas Waghmare, Founder & Creator of Calculatorship

---

## 1. Statutory Framework & Primary Sources
- **Governing Legislation:** Section 139(8A) and Section 140B of the Income-tax Act, 1961 (introduced by Finance Act, 2022).
- **Statutory Filing Window:**
  - Can be filed within **24 months** from the end of the relevant Assessment Year (AY).
  - Example: For FY 2023-24 (AY 2024-25), ITR-U can be filed up to **31 March 2027**.
- **Additional Tax Slabs under Section 140B:**
  - **Window 1 (Within 12 months from end of relevant AY):** **25% additional tax** computed on the aggregate of tax payable plus interest under Sections 234A, 234B, and 234C.
  - **Window 2 (Between 12 and 24 months from end of relevant AY):** **50% additional tax** computed on the aggregate of tax payable plus interest.
- **Strict Statutory Prohibitions (Para 139(8A) Provisos):**
  - Cannot be filed to claim a **tax refund** or increase an existing refund.
  - Cannot be filed to declare a **loss** or increase an existing loss.
  - Cannot be filed to reduce total tax liability declared in an earlier return.
  - Ineligible if search/seizure (Section 132), survey (Section 133A), or prosecution proceedings have been initiated for that assessment year.

---

## 2. Mathematical Worked Scenario (Verified with Python)
- **Profile:** Taxpayer omitted ₹4,00,000 of interest and short-term capital gains for AY 2024-25.
- **Tax Liability Breakdown:**
  - Base Tax in 30% slab (+4% cess = 31.2%): ₹1,24,800.00.
  - Mandatory Interest (Sections 234A/B/C): ₹25,200.00.
  - Aggregate Base Liability ($T + I$): **₹1,50,000.00**.
- **Filing within Window 1 (<12 Months):**
  $$\text{Additional Tax (25%)} = 25\% \times ₹1,50,000 = \mathbf{₹37,500.00}$$
  $$\text{Total Payable} = ₹1,50,000 + ₹37,500 = \mathbf{₹1,87,500.00}$$
- **Filing within Window 2 (12 to 24 Months):**
  $$\text{Additional Tax (50%)} = 50\% \times ₹1,50,000 = \mathbf{₹75,000.00}$$
  $$\text{Total Payable} = ₹1,50,000 + ₹75,000 = \mathbf{₹2,25,000.00}$$
- **Penalty for Delay:** Delaying filing from Window 1 to Window 2 costs an extra **₹37,500.00**.
