# Primary Source Research: SGB Calculator (`/sgb-calculator`)

- **Topic:** Sovereign Gold Bond (SGB) Returns, Coupon Interest, Secondary Market Discount/Premium, & Budget 2026 Tax Calculator
- **Applicable Assessment Year / FY:** FY 2026-27 (AY 2027-28)
- **Verified Date:** 26 November 2026

## Primary Official Sources

1. **Reserve Bank of India (RBI) — Sovereign Gold Bond Scheme FAQs (`rbi.org.in`):**
   - Denomination: 1 unit = 1 gram of 999 purity gold. Minimum investment 1 gram; maximum 4 kg per financial year for individuals and HUFs (20 kg for trusts).
   - Valuation & Redemption Benchmark: Simple average of closing price of 999 purity gold published by the **India Bullion and Jewellers Association (IBJA)** for the last **3 working days** preceding the subscription/redemption date.
   - Coupon Interest: Fixed **2.50% per annum** paid semi-annually directly to the linked bank account, calculated on the **initial nominal issue price** (NOT on fluctuating market gold prices). Last primary tranche issued was **2023-24 Series IV (Feb 12–16, 2024)** at ₹6,263/g (₹6,213/g online with ₹50/g digital discount).
   - Tenure & Exit: 8-year maturity from date of issue; premature redemption allowed with RBI after **5th year** on semi-annual interest payout dates; tradable anytime on NSE/BSE exchanges in demat form.

2. **Income Tax Department & Finance Act 2026 (`incometaxindia.gov.in`) — Budget 2026 Section 70 Amendment (effective 1 April 2026):**
   - Section 70 of the Income-tax Act, 2025 (replacing Section 47(viic) of the 1961 Act): Capital gains exemption on SGB redemption at 8-year maturity applies **strictly to individual taxpayers who originally subscribed at RBI primary issuance and held continuously until final maturity**.
   - **Secondary Exchange Buyers (NSE/BSE):** Individuals who buy existing SGB tranches on stock exchanges do **NOT** receive maturity capital gains tax exemption under Budget 2026 rules. Long-term gains (>12 months listed bond holding) attract **12.5% LTCG** without indexation; <=12 months attract **slab rate STCG** (plus applicable surcharge and 4% Health & Education Cess).
   - **2.50% Semi-Annual Interest:** Fully taxable under "Income from Other Sources" at personal marginal slab rate; zero TDS deducted.

3. **Comparison Benchmark Tax Rules (SEBI / Income Tax Act):**
   - **Gold ETF:** Expense ratio (commonly ~0.30%–0.80% p.a.), no 3% GST, 12.5% LTCG after >12 months.
   - **Physical Gold (Coins/Bars/Jewellery):** 3% GST on purchase + 8%–25% jewellery making charges, locker costs, 12.5% LTCG after >24 months.

## Calculation Logic Verified in Code (`sgb_calc`)

- **Grams Held `G`**: Directly entered, or `floor(InvestedAmount / PurchasePrice)` if entering rupee budget.
- **Total Semi-Annual Interest Received (Pre-Tax & Post-Tax)**:
  - Annual gross coupon = `G * OriginalIssuePrice * 0.025` (paid half-yearly = `Annual / 2` per 6 months).
  - Over `Y` held years (or remaining years to maturity): `GrossCoupon = Annual * Y`.
  - Post-tax coupon = `GrossCoupon * (1 - TaxSlab * 1.04)` (with optional 4% cess included in effective marginal rate `slabWithCess` clear toggle/note).
- **Projected Redemption Value at Exit Year `Y`**:
  - `ExitGoldPrice = SpotOrIssueBase * (1 + g)^Y`
  - `MaturityCapitalValue = G * ExitGoldPrice`
  - `CapitalGain = MaturityCapitalValue - (G * ActualPurchasePrice)`
- **Capital Gains Tax**:
  - `Primary Subscriber & Full 8-Year RBI Maturity`: `Tax = 0` (exempt u/s 70 / 47(viic)).
  - `Secondary Market Buyer OR Premature Exit`: `12.5% * 1.04 = 13.0%` on positive gain if holding > 1 year (or `slab * 1.04` if <= 1 year; loss capped at 0 tax).
- **XIRR / Effective Annualized Post-Tax Return**: Solve exact internal rate of return across `t = 0` (`-InitialOutlay`), semi-annual cash flows (`t = 0.5, 1.0, ..., Y`, net of tax slab on coupon), and final redemption (`+NetMaturityProceeds` at `t = Y`) via Newton/bisection!
- **Gold ETF & Physical Gold Alternative Net Value**:
  - Gold ETF (`TER = e`): `SpotBase * G * (1 - e)^Y * (1 + g)^Y`, minus `12.5% * 1.04` on gain.
  - Physical Gold (`Making = m%`, `3% GST` on initial purchase): Purchase budget buys `EffectiveGoldCapital = Outlay / ((1 + m) * 1.03)`, grows at `(1 + g)^Y`, minus `12.5% * 1.04` LTCG on positive profit.
