# CalculatorShip — Financial Content Accuracy, Math Verification & Trust Review (`FINANCIAL_CONTENT_REVIEW.md`)

**Audit Date:** 27 November 2026  
**Scope:** Mathematical verification across all **31** interactive tools, static HTML vs live JS reconciliation, financial copy & AI-scaffolding cleanup audit, citation quality check (`277` homepage links), and formal regulatory **Verification Register** (never guessing unverified statutory numbers).

---

## 1. Independent Mathematical Verification Summary

### 1.1 Existing Unit Coverage (`tests/calculators.test.js` — `29/29 PASS`)
`node tests/calculators.test.js` currently verifies **12** core formulas against expected outputs (`SIP`, `Gratuity 15/26`, `Compound Interest`, `RD`, `PPF`, `GST`, `Stock Average / Target / Break-Even`, `Salary Hike`, `FY 2026-27 Income Tax`, `SGB`, `Cumulative & Non-Cumulative FD`).  
**Gap:** **19** of the **31** interactive calculator scripts are NOT yet covered by automated regression assertions (`epf-calculator`, `swp-calculator`, `emi-calculator`, `step-up`, `goal`, `lumpsum`, `budget-planner`, `hra-calculator`, `in-hand-salary-calculator`, `inflation-calculator`, `nps-calculator`, `simple-interest-calculator`, `cagr-calculator`, `8th-pay-commission`, + `5` guide-embedded tools). Phase 4 & 7 must expand `tests/calculators.test.js` across **all 31 tools**.

### 1.2 Verified Major Mathematical & SSR-vs-JS Discrepancies (Fix in Phase 4)

| Calculator File | Static HTML Pre-Rendered Value (No-JS View) | Live JS Output / Independent Mathematical Truth | Severity & Root Cause |
|---|---|---|---|
| **`epf-calculator.html`** (`:286–298, 635`) | Total Corpus: **`₹1,46,42,000`** (`Empr: ₹11,70,000`, `Int: ₹96,45,000`) | Live JS outputs **`₹2,36,20,865`** (`Empr: ₹33,76,878`, `Int: ₹1,62,67,110`)! **AND** JS `:635` uses simplified `(currBalance + yearDeposit / 2) * rate` instead of statutory EPFO monthly running-balance interest (`₹2,36,93,504`). | **CRITICAL** — Static HTML understates EPF corpus by `₹90+ Lakh` (`38%`) while JS understates monthly compounding slightly by `₹72,639`. Sync both to true EPFO monthly accrual credited annually! |
| **`swp-calculator.html`** (`:359, 449–451, 469`) | Remaining Corpus (SSR & Worked Ex): **`₹1,82,35,841`** (`Yr 1: ₹1,01,95,595`); Ex 2 (`:469`) states `"pension of ₹45,00,000 total over 15 years"` | Live JS & Python (`i = r/1200`, interest accrued before end-of-month withdrawal) produce **`₹2,00,18,303`** (`Yr 1: ₹1,01,87,614`)! Also `₹45,000/mo × 180` = `₹81.00 Lakh` (as `:471` correctly says), making `:469`'s `"₹45,00,000 total"` an editorial typo. | **CRITICAL** — `₹17.82 Lakh` contradiction between hero card / worked prose vs live JS engine on page load. |
| **`emi-calculator.html`** (`:323–327, 419, 444, 450`) | Interest Saved: **`₹12,48,220`**, Total Payable: **`₹91,65,659`**, Payoff: **`15.4 years`** | Live JS & independent Python amortization produce **`₹13,89,250`** saved, **`₹90,24,629`** payable, **`187` months (`15.58 years`)**! Also `:444` `"highest Fixed return"` & `:450` lowercase `"manage..."`. | **HIGH** — Static SSR & worked example (`:419`) underestimate prepayment interest saved by `₹1.41 Lakh`. |
| **`income-tax-calculator.html`** (`:315–323, 415–425`) | SSR New Tax: **`₹1,32,600`**, Old Tax: **`₹1,37,800`**, Verdict: `New Regime saves ₹5,200` | Live JS & worked FY 2026-27 example (`:415–425`) yield **`₹97,500`** New vs **`₹1,40,400`** Old (`New Regime saves ₹42,900`). Line `:457` & FAQ `:492` assert flat `14%` Corporate NPS (`Sec 80CCD(2)`) without clarifying New (`14%` Finance Act 2024) vs Old private (`10%`, `FACT_CHECK.md:21`). | **CRITICAL** — SSR card displays pre-Budget 2025/stale tax liabilities on initial load. |
| **`in-hand-salary-calculator.html`** (`:277–293, 335–366`) | SSR In-Hand: **`₹76,450/mo`**, Gross: **`₹10,48,000`**, Tax: **`₹55,000`** | Live JS outputs **`₹80,904/mo`**, Gross: **`₹10,26,046`**, Tax: **`₹0`** (`u/s 87A` rebate under New Regime up to ₹12L taxable)! Table `:335` mixes `₹1,800 EPF cap` text while Ex 1/2 (`:316, 327`) & JS use full uncapped `12% Basic`. | **CRITICAL** — Users loading page or without JS see false `₹55,000` tax liability on ₹12L CTC. |
| **`step-up.html`** (`:283, 358, 362, 450, 455, 519`) | SSR Gain: `₹14,72,397`, Total: **`₹33,84,888`**; FAQ (`:519`) cites `₹2.03 Crore` | Live JS computes Gain: **`₹14,61,835`**, Total: **`₹33,74,326`** (`10%` annual step-up); 20-year exact corpus = **`₹1,98,88,715`** (`₹1.99 Crore`, matching hero `:283`, contradicting FAQ `:519` `₹2.03 Crore`). Typo `"crorepatit"` (`:466`); lacks inflation-adjusted option. | **HIGH** — Static numbers contradict live calculator (`₹10.5k`–`₹4.1L` diffs) & internal FAQ. |

### 1.3 Minor SSR / Formatting / Bounds Defects (`14` Additional Tools)

- **SSR vs JS suffix/placeholder diffs:** `cumulative-fd-calculator` (`--` at `res-cfd-tax`), `sgb-calculator` (`--` at `:353`, `10.34%` SSR `:352` vs `9.95%` Ex `:387`), `goal` (`₹19,820` SSR vs `₹19,819` JS), `repo-rate-hike-home-loan-emi-impact-india` (`21 months` vs `27 months (2.3 years)`), `epf-withdrawal-rules` (`₹36,29,540` vs `₹36,28,003`), `nps-calculator` (`₹1,13,96,000` vs `₹1,13,96,627`), `recurring-deposit` (`₹3,56,830` vs `₹3,56,829`), `salary-hike` (`+₹2,40,000` suffix, `₹98,570` prose `:605` vs `₹98,571` JS), `stock-average` (`₹90,000` vs `₹90,000.00`), `us-stocks` (`twelve-point-five percent` phrasing `:546`).
- **Missing Input Clamping (`14` script pages with `clamp=False`):** Typing negative numbers, `0%`, or `500` years breaks outputs or throws `NaN`/`Infinity` silently. Add uniform clamp + visible status hint across all 31 calculators in Phase 4.
- **US Number Formatting (`index.html:374–438`):** Pre-rendered SSR schedule rows output `₹120,000`, `₹1,615,266` while Indian style is `₹1,20,000`, `₹16,15,266`. Also `llms-full.txt:33` vs `task-1765.log:83` rounds `+14.37%` / `+14.38%` (`(9991479 - 8735731)/8735731 = 14.3748% -> 14.37%`). Reconcile cleanly.

---

## 2. Homepage & Editorial Integrity Audit

1. **Homepage Unsupported Claims Check (`index.html:448–451`):**
   - `index.html:449` cites `AMFI` SIP inflows (`₹32,160 crore in October 2026`, `₹32,490 crore in September 2026`). Because we cannot independently access external live web AMFI monthly press releases inside this audit without owner verification, these two **October/September 2026 rupee figures are placed in Section 4 (Verification Register)**.
   - Direct vs Regular benchmark (`llms-full.txt:33`, `direct-vs-regular-mutual-funds`): Mathematical illustration (`12%` vs `11%` over 20 yrs = `₹99.91L` vs `₹87.36L`, `+14.37%`) is arithmetically exact for an assumed `1.0%` TER difference; ensure phrasing clearly labels `12%` and `11%` as illustrative net rates, never universal market averages.
2. **Editorial & AI-Text Defects Across Existing Pages:**
   - **`50000-salary-how-much-save-invest-spend.html`:** Uncleaned ChatGPT prompt instructions (`"Create a Table block:"`, `"CTA → Emergency Fund Calculator"`, `"[Use SIP Calculator →]"`) — rewrite/clean completely while preserving canonical URL & genuine worked numbers.
   - **Capitalization Corruption (`"Fixed"` in `>= 23` files):** Automated find/replace turned lowercase `"fixed"`/`"guaranteed"` into capitalized `"Fixed"` mid-sentence (`atal-pension`: `"the Fixed pension"`, `ppf-calculator`: `"earn Fixed sovereign"`, `ctc-vs-in-hand`: `"is Fixed fixed"`, `fd-calculator:393`: `"at a Fixed"`, `50000-salary`: `"Fixed outcomes"`). Clean every occurrence carefully (`keeping genuine nouns like Fixed Deposit`).
   - **Prompt Scaffolding (`Step / Phase / Stage`) in `9` files & Spam Heading (`lumpsum.html:412`):** Replace artificial `"Phase 2 / Stage 3"` labels (`emi-calculator:382–385`, `income-tax-calculator:376–379`, `lumpsum:405–406`) and rewrite `lumpsum.html:412`.
3. **Citation Quality Gap (`277` Domain-Root Links Across `112` Files):**
   - Regulatory citations (`incometaxindia.gov.in` 119x, `rbi.org.in` 55x, `amfiindia.com` 45x, `sebi.gov.in` 39x) overwhelmingly point to generic homepages (`https://incometaxindia.gov.in`) instead of deep statutory portals, circular indices, or official FAQ pages. Verify real deep official URLs during Phase 5–6 (`without inventing unverified URLs`).

---

## 3. Mandatory Verification Register (Items Requiring Official Source Confirmation Before Final Copy Freeze)

**Zero-Guesswork Rule:** None of the statutory rates, thresholds, or third-party survey claims below may be fabricated or silently altered until checked directly against primary official government/institutional notices in Phase 5/6 (or annotated clearly with `TODO(verify):` / conservative neutral phrasing if unverifiable):

| # | Claim / Threshold on Site | Conflicting State / Ambiguity Observed | Affected Files (`Verified Count`) | Official Primary Authority to Check |
|---|---|---|---|---|
| **1** | **GST 12% & 28% Slabs (`5%, 12%, 18%, 28%`)** | Whether CBIC / 56th GST Council notifications consolidated 12%/28% slabs after `2025` reforms | `gst-calculator.html`, `data/rates.json:84–90`, `blog.html:322`, `how-gold-price-is-decided-in-india-guide` | **CBIC / GST Council** (`cbic-gst.gov.in` / `gstcouncil.gov.in`) |
| **2** | **Section 194A Bank FD / RD TDS Threshold** | `recurring-deposit-rd-calculator-guide-india.html`, `FACT_CHECK.md:36` state **`₹40,000`**, whereas `fd-calculator.html:282` & `llms-full.txt:22` state **`₹50,000` (general) / `₹1,00,000` (senior)** post-Finance Act 2025 | `5` files (`₹40k` context) vs `fd-calculator`, `cumulative-fd-calculator`, `llms-full.txt` | **Income Tax Dept / Finance Act 2025** (`incometax.gov.in`, Sec 194A / Act 2025 Sec 393) |
| **3** | **TCS on LRS Threshold (`₹7 Lakh` vs `₹10 Lakh`)** | `3` guides still state `₹7 Lakh` LRS TCS threshold vs Finance Act 2025 `₹10 Lakh` revision | `form-26as-vs-ais-vs-tis-guide.html`, `tcs-on-lrs-overseas-remittance-guide.html`, `us-stocks-india-tax-schedule-fa-guide.html` | **CBDT / Income Tax Dept** (Sec 206C(1G)) |
| **4** | **Mahila Samman Savings Certificate (`MSSC`) Status** | MSSC (`7.5%`) scheme deposit window was notified until `31 March 2025`; site still mixes active vs sunset status | `5` files (`mahila-samman-savings-certificate-mssc-guide.html`, `ppf-calculator`, `blog.html`, `guides/fd-and-fixed-income`, `NEEDS-VERIFICATION.md`) | **Department of Economic Affairs / India Post** (`dea.gov.in`, `indiapost.gov.in`) |
| **5** | **Income-tax Act, 2025 & Draft Rules 2026 (`Rule 279`, `Form 124`, `Sec 70 / 202 / 393`)** | Verify enacted gazette numbering & effective commencement rules (`e.g. Form 12BB -> Form 124`, `Sec 80C -> 123`, `Sec 47(viic) -> Sec 70`) | `11` files (`income-tax-act-2025-old-vs-new-section-mapping-guide.html`, `sgb-calculator.html`, `hra-exemption-rent-paid-to-parents-india.html`, etc.) | **eGazette / Income Tax Dept** (`egazette.gov.in`, `incometax.gov.in`) |
| **6** | **AMFI Monthly SIP Inflows (`Sep/Oct 2026`: `₹32,490 Cr` / `₹32,160 Cr`)** | Exact AMFI September / October 2026 reported SIP contribution totals | `index.html:449` | **AMFI India MF Data** (`amfiindia.com`) |
| **7** | **Aon Annual Salary Survey `2026–27` (`9.1%` hike, `18.0%` turnover)** | Verify exact published report numbers vs Business Standard coverage (`Oct 2026`), or clarify survey attribution precisely | `salary-hike-calculator.html:639–646` | **Aon India Survey / Primary Press Release** |
| **8** | **8th Pay Commission Fitment Factor (`2.28`) & Timeline** | Confirm clearly styled **illustrative hypothesis / estimator assumption** (`not official Gazette DoPT/Cabinet award`) | `8th-pay-commission-salary-calculator-fitment-factor.html` | **Ministry of Finance / DoPT** (`doe.gov.in` / `pib.gov.in`) |
| **9** | **NACH Bank Bounce Fees & Gold Jewellery GST Rule** | SBI `₹250 + GST`, HDFC `₹450–₹550 + GST`, ICICI `₹500 + GST`; Gold `3%` composite jewellery bill vs `3% metal + 5% separate making job-work` (`how-gold-price:275 vs 286`) | `what-happens-if-you-miss-sip-payment.html:104`, `how-gold-price-is-decided-in-india-guide.html:275,286,322` | **SBI / HDFC / ICICI Tariff Schedules** & **CBIC Bullion/Jewellery FAQs** |
