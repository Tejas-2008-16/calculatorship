# Calculatorship Content Consolidation Map

**Branch:** `fix/consolidate`  
**Live HTML files remaining:** 100 (112 on `main` minus 1 merged duplicate and 11 removed off-topic pages)  
**Tiers:**
- **Tier 1:** Calculators + SIP/MF guides that directly explain them
- **Tier 2:** Other investing/savings guides
- **Tier 3:** Law- or rate-dependent pages (all tax, EPF, NPS rules, 8th Pay Commission, slabs, ITR-1, leave encashment, life insurance tax, 80GG, Form 26AS/AIS, repo rate, Income-tax Act mapping)

---

## 1. Duplicate Group Merged

| Tier | Search Question | Keeper | Merged Page | Unique Sections Moved |
| :--- | :--- | :--- | :--- | :--- |
| Tier 1 | What happens if I pause, stop, or miss a SIP payment? | `/sip-pause-vs-stop-mutual-fund` | `/what-happens-if-you-miss-sip-payment` | NACH bounce, 3-miss auto-cancellation, recovery checklist (already covered in keeper) |

---

## 2. Calculators Check (Real Pages vs `?calc=` Widget)

### Real Dedicated Calculator Pages on `main`
- `/sip` (`sip.html` — "SIP Calculator India — Mutual Fund Return Estimator"; note: `vercel.json` also has `/sip -> /?calc=sip#home-calc-widget`)
- `/cagr-calculator`
- `/compound-interest-calculator`
- `/simple-interest-calculator`
- `/epf-calculator`
- `/gratuity-calculator`
- `/gst-calculator`
- `/hra-calculator`
- `/in-hand-salary-calculator`
- `/inflation-calculator`
- `/nps-calculator`
- `/scss-calculator` (note: `vercel.json` also redirects `/scss-calculator -> /?calc=scss#home-calc-widget`)
- `/ssy-calculator` (note: `vercel.json` also redirects `/ssy-calculator -> /?calc=ssy#home-calc-widget`)
- `/advance-tax-calculator`

### Folded into Homepage Widget (`/?calc=...#home-calc-widget`) or Missing Dedicated Pages
| Calculator | Current Status | Recommendation |
| :--- | :--- | :--- |
| **Lumpsum** | Redirected to `/?calc=lumpsum#home-calc-widget` | **Recommend creating dedicated `/lumpsum-calculator` page** (not created yet) |
| **Step-Up SIP** | Redirected to `/?calc=sip#home-calc-widget` | **Recommend creating dedicated `/step-up-sip-calculator` page** (not created yet) |
| **EMI** | Redirected to `/?calc=emi#home-calc-widget` | **Recommend creating dedicated `/emi-calculator` page** (not created yet) |
| **FD** | Redirected to `/?calc=fd#home-calc-widget` | **Recommend creating dedicated `/fd-calculator` page** (not created yet) |
| **Cumulative FD** | Redirected to `/?calc=fd#home-calc-widget` | **Recommend creating dedicated `/cumulative-fd-calculator` page** (not created yet) |
| **Income Tax** | Redirected to `/?calc=tax#home-calc-widget` | **Recommend creating dedicated `/income-tax-calculator` page** (not created yet) |
| **Goal Planner** | No dedicated page | **Recommend creating dedicated `/goal-planner-calculator` page** (not created yet) |
| **RD** | Guide only (`/recurring-deposit-rd-calculator-guide-india`) | **Recommend creating dedicated `/rd-calculator` page** (not created yet) |
| **SWP** | Guide only (`/swp-systematic-withdrawal-plan-guide`) | **Recommend creating dedicated `/swp-calculator` page** (not created yet) |
| **PPF** | No dedicated page | **Recommend creating dedicated `/ppf-calculator` page** (not created yet) |
| **Budget Planner** | Guide only (`/50000-salary-how-much-save-invest-spend`) | **Recommend creating dedicated `/budget-planner-calculator` page** (not created yet) |
| **Salary Hike** | No dedicated page | **Recommend creating dedicated `/salary-hike-calculator` page** (not created yet) |
| **SGB** | Guide only (`/sovereign-gold-bond-sgb-guide-india`) | **Recommend creating dedicated `/sgb-calculator` page** (not created yet) |

---

## 3. All Live Pages by Tier

### Tier 1 — Calculators & Core SIP/MF Guides
| URL | Search Question / Purpose |
| :--- | :--- |
| `/sip` | SIP return calculator |
| `/cagr-calculator` | CAGR calculator |
| `/compound-interest-calculator` | Compound interest calculator |
| `/simple-interest-calculator` | Simple interest calculator |
| `/epf-calculator` | EPF corpus & EPS split calculator |
| `/gratuity-calculator` | Gratuity calculator |
| `/gst-calculator` | GST calculator |
| `/hra-calculator` | HRA exemption calculator |
| `/in-hand-salary-calculator` | In-hand salary (CTC to take-home) calculator |
| `/inflation-calculator` | Inflation calculator |
| `/nps-calculator` | NPS Tier-1 corpus & pension calculator |
| `/scss-calculator` | SCSS quarterly payout calculator |
| `/ssy-calculator` | Sukanya Samriddhi Yojana (SSY) calculator |
| `/advance-tax-calculator` | Advance tax calculator |
| `/how-to-start-your-first-sip-step-by-step` | How to start your first SIP step by step |
| `/how-to-use-sip-calculator-complete-guide` | How to use a SIP calculator |
| `/best-date-for-sip-in-india` | Best date for SIP in India |
| `/monthly-sip-needed-for-1-crore-3-crore-goals` | Monthly SIP needed for ₹1 Cr / ₹3 Cr goals |
| `/sip-pause-vs-stop-mutual-fund` | SIP pause vs stop vs missed payment |
| `/sip-vs-lumpsum` | SIP vs Lumpsum |
| `/mutual-fund-categories-guide` | Mutual fund categories guide |
| `/what-is-flexi-cap-fund-india-beginners` | What is a Flexi Cap mutual fund |
| `/nifty-50-index-fund-guide-india` | Nifty 50 index fund guide |
| `/direct-vs-regular-mutual-funds` | Direct vs Regular mutual funds |
| `/what-is-nav-in-mutual-funds` | What is NAV in mutual funds |
| `/how-to-read-mutual-fund-statement-india` | How to read mutual fund statement (CAS & factsheet) |
| `/how-to-redeem-mutual-funds-india` | How to redeem mutual funds |
| `/mutual-fund-nomination-guide-india` | Mutual fund nomination guide |
| `/swp-systematic-withdrawal-plan-guide` | SWP (Systematic Withdrawal Plan) guide |
| `/systematic-transfer-plan-stp-guide` | STP (Systematic Transfer Plan) guide |
| `/cagr-vs-xirr-vs-absolute-return-guide-india` | CAGR vs XIRR vs Absolute Return |
| `/rule-of-72-114-144` | Rule of 72, 114 & 144 |

### Tier 2 — Other Investing, Savings & Personal Finance Guides
| URL | Search Question / Purpose |
| :--- | :--- |
| `/how-to-build-1-crore-corpus-30000-salary-india` | How to build ₹1 Cr corpus on ₹30,000 salary |
| `/50000-salary-how-much-save-invest-spend` | ₹50,000 salary budget (50/30/20) |
| `/portfolio-rebalancing-guide-india` | Portfolio rebalancing guide |
| `/emergency-fund-guide-india` | Emergency fund guide |
| `/retirement-planning-india` | Retirement planning India |
| `/fd-interest-calculation-guide` | FD interest calculation guide |
| `/fd-vs-mutual-funds-india` | FD vs Mutual Funds |
| `/recurring-deposit-rd-calculator-guide-india` | Recurring Deposit (RD) guide |
| `/gold-vs-mutual-funds` | Gold vs Mutual Funds |
| `/sovereign-gold-bond-sgb-guide-india` | Sovereign Gold Bond (SGB) guide |
| `/silver-etf-vs-gold-etf-india-tax-guide` | Silver ETF vs Gold ETF |
| `/how-gold-price-is-decided-in-india-guide` | How gold price is decided in India |
| `/nps-vs-mutual-funds` | NPS vs Mutual Funds |
| `/sukanya-samriddhi-yojana-ssy-guide` | Sukanya Samriddhi Yojana (SSY) guide |
| `/senior-citizen-investment-options` | Senior citizen investment options |
| `/scss-vs-fixed-deposit` | SCSS vs Fixed Deposit |
| `/post-office-monthly-income-scheme-pomis-guide` | Post Office Monthly Income Scheme (POMIS) |
| `/post-office-time-deposit-potd-guide` | Post Office Time Deposit (POTD) |
| `/national-savings-certificate-nsc-guide` | National Savings Certificate (NSC) |
| `/kisan-vikas-patra-kvp-guide` | Kisan Vikas Patra (KVP) |
| `/rbi-floating-rate-savings-bonds-guide` | RBI Floating Rate Savings Bonds |
| `/rbi-retail-direct-scheme-guide` | RBI Retail Direct |
| `/treasury-bills-india-guide` | Treasury Bills India guide |
| `/reits-and-invits-in-india-guide` | REITs and InvITs in India |
| `/stock-average-calculator-guide-india` | Stock averaging guide |
| `/term-insurance-vs-endowment-plans` | Term insurance vs Endowment plans |
| `/ulips-vs-mutual-funds-india` | ULIPs vs Mutual Funds |
| `/pmjjby-pmsby-jan-suraksha-scheme-guide` | PMJJBY & PMSBY Jan Suraksha schemes |
| `/credit-score-guide-india` | Credit score / CIBIL guide |
| `/home-loan-interest-and-pre-emi-guide` | Home loan interest & pre-EMI guide |
| `/car-loan-emi-calculator-guide-india` | Car loan EMI guide |
| `/ctc-vs-in-hand-salary-explained` | CTC vs in-hand salary explained |

### Tier 3 — Law- or Rate-Dependent Pages
| URL | Search Question / Purpose |
| :--- | :--- |
| `/mutual-fund-taxation-india-complete-guide` | Mutual fund taxation in India |
| `/unified-pension-scheme-ups-guide` | Unified Pension Scheme (UPS) guide |
| `/section-80ccd2-corporate-nps-guide` | Section 80CCD(2) Corporate NPS |
| `/epf-withdrawal-rules-25-percent-minimum-balance` | EPF withdrawal rules (25% minimum balance) |
| `/repo-rate-hike-home-loan-emi-impact-india` | Repo rate hike & home loan EMI impact |
| `/8th-pay-commission-salary-calculator-fitment-factor` | 8th Pay Commission salary & fitment factor |
| `/old-vs-new-tax-regime` | Old vs New Tax Regime |
| `/income-tax-slabs-india-2026` | Income Tax Slabs India 2026 |
| `/income-tax-act-2025-old-vs-new-section-mapping-guide` | Income-tax Act 2025 Old vs New Section Mapping |
| `/tax-by-salary-guide` | Tax by salary guide (₹5L to ₹1 Cr) |
| `/80c-deductions-guide` | Section 80C deductions guide |
| `/health-insurance-80d-tax-deduction-guide` | Section 80D health insurance deduction |
| `/elss-tax-saving` | ELSS tax saving mutual funds |
| `/hra-exemption-rent-paid-to-parents-india` | HRA exemption on rent paid to parents |
| `/advance-tax-india-guide` | Advance tax India guide |
| `/dividend-income-tax-india-guide` | Dividend income tax India |
| `/form-26as-vs-ais-vs-tis-guide` | Form 26AS / AIS / TIS |
| `/how-to-file-itr-1-online-salaried-guide` | ITR-1 online filing |
| `/leave-encashment-tax-exemption-guide` | Leave encashment tax |
| `/life-insurance-tax-deduction-india-guide` | Life insurance tax (80C/10(10D)) |
| `/section-80gg-rent-deduction-without-hra-guide` | Section 80GG rent deduction |
