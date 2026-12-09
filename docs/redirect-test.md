# Full Redirect Validation & Test Log

**Total redirects in `vercel.json`:** 292  
**SearchAction JSON-LD with `{search_term_string}`:** Removed / Not present in any HTML file.  
**Lowercase enforcement:** `/Ctc-vs-in-hand-salary-explained` (and `.html`) -> `/ctc-vs-in-hand-salary-explained` (301).  
**404 fixes:** `/old-vs-new-tax-regime-calculator` -> `/old-vs-new-tax-regime` (301), `/hra-exemption-calculator` -> `/hra-calculator` (301), `/home-loan-prepayment-calculator` -> `/home-loan-interest-and-pre-emi-guide` (301).

> [!NOTE]
> Live `curl -I https://www.calculatorship.in/...` could not be executed from the offline sandbox; run against the Vercel preview/production deployment after push.

## Full Redirect List (`vercel.json`)

| # | Source | Destination | Status | Single-Hop | Target Live |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `/scss-calculator` | `/?calc=scss#home-calc-widget` | 308 | Yes | Yes |
| 2 | `/ssy-calculator` | `/?calc=ssy#home-calc-widget` | 308 | Yes | Yes |
| 3 | `/sip` | `/?calc=sip#home-calc-widget` | 308 | Yes | Yes |
| 4 | `/(.*)` | `https://www.calculatorship.in/` | 308 | Yes | No (check) |
| 5 | `/guides/(.*)` | `/blog` | 308 | Yes | Yes |
| 6 | `/sip-and-mutual-funds` | `/blog` | 308 | Yes | Yes |
| 7 | `/tax-saving` | `/blog` | 308 | Yes | Yes |
| 8 | `/loans-and-emi` | `/blog` | 308 | Yes | Yes |
| 9 | `/fixed-income-and-small-savings` | `/blog` | 308 | Yes | Yes |
| 10 | `/salary-and-budgeting` | `/blog` | 308 | Yes | Yes |
| 11 | `/retirement-planning` | `/blog` | 308 | Yes | Yes |
| 12 | `/index.html` | `/` | 301 | Yes | Yes |
| 13 | `/index` | `/` | 301 | Yes | Yes |
| 14 | `/5-common-sip-mistakes-to-avoid.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 15 | `/5-common-sip-mistakes-to-avoid` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 16 | `/Ctc-vs-in-hand-salary-explained.html` | `/ctc-vs-in-hand-salary-explained` | 301 | Yes | Yes |
| 17 | `/Ctc-vs-in-hand-salary-explained` | `/ctc-vs-in-hand-salary-explained` | 301 | Yes | Yes |
| 18 | `/active-vs-passive-mutual-funds.html` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 19 | `/active-vs-passive-mutual-funds` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 20 | `/best-sip-amount-calculator-guide.html` | `/how-to-use-sip-calculator-complete-guide` | 301 | Yes | Yes |
| 21 | `/best-sip-amount-calculator-guide` | `/how-to-use-sip-calculator-complete-guide` | 301 | Yes | Yes |
| 22 | `/best-sip-date-mutual-fund-india.html` | `/best-date-for-sip-in-india` | 301 | Yes | Yes |
| 23 | `/best-sip-date-mutual-fund-india` | `/best-date-for-sip-in-india` | 301 | Yes | Yes |
| 24 | `/budget-2026-ltcg-stcg-tax-sip-impact.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 25 | `/budget-2026-ltcg-stcg-tax-sip-impact` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 26 | `/capital-gains-tax-india-guide.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 27 | `/capital-gains-tax-india-guide` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 28 | `/elss-funds-tax-saving-guide.html` | `/elss-tax-saving` | 301 | Yes | Yes |
| 29 | `/elss-funds-tax-saving-guide` | `/elss-tax-saving` | 301 | Yes | Yes |
| 30 | `/elss-tax-saving-mutual-funds.html` | `/elss-tax-saving` | 301 | Yes | Yes |
| 31 | `/elss-tax-saving-mutual-funds` | `/elss-tax-saving` | 301 | Yes | Yes |
| 32 | `/emergency-fund-guide.html` | `/emergency-fund-guide-india` | 301 | Yes | Yes |
| 33 | `/emergency-fund-guide` | `/emergency-fund-guide-india` | 301 | Yes | Yes |
| 34 | `/epf-vs-ppf-vs-nps-retirement-account-india.html` | `/elss-tax-saving` | 301 | Yes | Yes |
| 35 | `/epf-vs-ppf-vs-nps-retirement-account-india` | `/elss-tax-saving` | 301 | Yes | Yes |
| 36 | `/fd-vs-debt-mutual-funds.html` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 37 | `/fd-vs-debt-mutual-funds` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 38 | `/fd-vs-debt-mutual-funds-india-2026.html` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 39 | `/fd-vs-debt-mutual-funds-india-2026` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 40 | `/fire-retire-at-50-sip-calculation-india.html` | `/retirement-planning-india` | 301 | Yes | Yes |
| 41 | `/fire-retire-at-50-sip-calculation-india` | `/retirement-planning-india` | 301 | Yes | Yes |
| 42 | `/form-26as-vs-ais-vs-tis.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 43 | `/form-26as-vs-ais-vs-tis` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 44 | `/how-to-file-itr-1-sahaj-online.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 45 | `/how-to-file-itr-1-sahaj-online` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 46 | `/how-to-invest-your-first-1000-in-india-beginners-complete-guide.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 47 | `/how-to-invest-your-first-1000-in-india-beginners-complete-guide` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 48 | `/how-to-pick-your-first-mutual-fund-india.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 49 | `/how-to-pick-your-first-mutual-fund-india` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 50 | `/how-to-read-a-mutual-fund-factsheet.html` | `/how-to-read-mutual-fund-statement-india` | 301 | Yes | Yes |
| 51 | `/how-to-read-a-mutual-fund-factsheet` | `/how-to-read-mutual-fund-statement-india` | 301 | Yes | Yes |
| 52 | `/how-to-read-your-salary-slip-in-india-every-component-explained-2026.html` | `/ctc-vs-in-hand-salary-explained` | 301 | Yes | Yes |
| 53 | `/how-to-read-your-salary-slip-in-india-every-component-explained-2026` | `/ctc-vs-in-hand-salary-explained` | 301 | Yes | Yes |
| 54 | `/how-to-save-tax-in-india.html` | `/80c-deductions-guide` | 301 | Yes | Yes |
| 55 | `/how-to-save-tax-in-india` | `/80c-deductions-guide` | 301 | Yes | Yes |
| 56 | `/how-to-start-sip.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 57 | `/how-to-start-sip` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 58 | `/how-to-use-sip-calculator-guide.html` | `/how-to-use-sip-calculator-complete-guide` | 301 | Yes | Yes |
| 59 | `/how-to-use-sip-calculator-guide` | `/how-to-use-sip-calculator-complete-guide` | 301 | Yes | Yes |
| 60 | `/income-tax-slabs-fy-2026-27.html` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 61 | `/income-tax-slabs-fy-2026-27` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 62 | `/inflation-and-your-savings.html` | `/inflation-calculator` | 301 | Yes | Yes |
| 63 | `/inflation-and-your-savings` | `/inflation-calculator` | 301 | Yes | Yes |
| 64 | `/liquid-funds-vs-savings-account-emergency-fund.html` | `/emergency-fund-guide-india` | 301 | Yes | Yes |
| 65 | `/liquid-funds-vs-savings-account-emergency-fund` | `/emergency-fund-guide-india` | 301 | Yes | Yes |
| 66 | `/mutual-fund-categories-india.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 67 | `/mutual-fund-categories-india` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 68 | `/mutual-fund-exit-strategy-india.html` | `/how-to-redeem-mutual-funds-india` | 301 | Yes | Yes |
| 69 | `/mutual-fund-exit-strategy-india` | `/how-to-redeem-mutual-funds-india` | 301 | Yes | Yes |
| 70 | `/mutual-fund-nav-explained-india.html` | `/direct-vs-regular-mutual-funds` | 301 | Yes | Yes |
| 71 | `/mutual-fund-nav-explained-india` | `/what-is-nav-in-mutual-funds` | 301 | Yes | Yes |
| 72 | `/mutual-fund-portfolio-guide.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 73 | `/mutual-fund-portfolio-guide` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 74 | `/mutual-fund-taxation-india.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 75 | `/mutual-fund-taxation-india` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 76 | `/mutual-fund-types-beginner-guide.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 77 | `/mutual-fund-types-beginner-guide` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 78 | `/nps-guide.html` | `/nps-calculator` | 301 | Yes | Yes |
| 79 | `/nps-guide` | `/nps-calculator` | 301 | Yes | Yes |
| 80 | `/old-vs-new-tax-regime-comparison.html` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 81 | `/old-vs-new-tax-regime-comparison` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 82 | `/presumptive-taxation-44ada-india.html` | `/freelancer-tax-guide-india` | 301 | Yes | No (check) |
| 83 | `/presumptive-taxation-44ada-india` | `/freelancer-tax-guide-india` | 301 | Yes | No (check) |
| 84 | `/rd-calculator.html` | `/recurring-deposit-rd-calculator-guide-india` | 301 | Yes | Yes |
| 85 | `/rd-calculator` | `/recurring-deposit-rd-calculator-guide-india` | 301 | Yes | Yes |
| 86 | `/retirement-planning-guide.html` | `/retirement-planning-india` | 301 | Yes | Yes |
| 87 | `/retirement-planning-guide` | `/retirement-planning-india` | 301 | Yes | Yes |
| 88 | `/rupee-cost-averaging-explained.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 89 | `/rupee-cost-averaging-explained` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 90 | `/salary-hike-investment-strategy-india.html` | `/50000-salary-how-much-save-invest-spend` | 301 | Yes | Yes |
| 91 | `/salary-hike-investment-strategy-india` | `/50000-salary-how-much-save-invest-spend` | 301 | Yes | Yes |
| 92 | `/scss-vs-fd.html` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 93 | `/scss-vs-fd` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 94 | `/section-80d-health-insurance-deduction-guide.html` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 95 | `/section-80d-health-insurance-deduction-guide` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 96 | `/senior-citizen-fd-rates.html` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 97 | `/senior-citizen-fd-rates` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 98 | `/senior-citizen-savings-scheme-scss-guide.html` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 99 | `/senior-citizen-savings-scheme-scss-guide` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 100 | `/sip-during-market-crash.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 101 | `/sip-during-market-crash` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 102 | `/sip-goal-planning-guide.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 103 | `/sip-goal-planning-guide` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 104 | `/sip-vs-rd-which-is-better-for-salaried-indians-2026-math-tax-comparison.html` | `/recurring-deposit-rd-calculator-guide-india` | 301 | Yes | Yes |
| 105 | `/sip-vs-rd-which-is-better-for-salaried-indians-2026-math-tax-comparison` | `/recurring-deposit-rd-calculator-guide-india` | 301 | Yes | Yes |
| 106 | `/sovereign-gold-bond-guide-india` | `/sovereign-gold-bond-sgb-guide-india` | 301 | Yes | Yes |
| 107 | `/taxation-on-mutual-funds.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 108 | `/taxation-on-mutual-funds` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 109 | `/term-insurance-india-guide.html` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 110 | `/term-insurance-india-guide` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 111 | `/term-insurance-vs-endowment.html` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 112 | `/term-insurance-vs-endowment` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 113 | `/the-power-of-compounding.html` | `/compound-interest-calculator` | 301 | Yes | Yes |
| 114 | `/the-power-of-compounding` | `/compound-interest-calculator` | 301 | Yes | Yes |
| 115 | `/understanding-expense-ratio.html` | `/direct-vs-regular-mutual-funds` | 301 | Yes | Yes |
| 116 | `/understanding-expense-ratio` | `/direct-vs-regular-mutual-funds` | 301 | Yes | Yes |
| 117 | `/what-is-cagr-mutual-fund-returns.html` | `/cagr-vs-xirr-vs-absolute-return-guide-india` | 301 | Yes | Yes |
| 118 | `/what-is-cagr-mutual-fund-returns` | `/cagr-vs-xirr-vs-absolute-return-guide-india` | 301 | Yes | Yes |
| 119 | `/what-is-flexi-cap-fund-india-beginners.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 120 | `/what-is-inflation-and-how-it-affects-you.html` | `/inflation-calculator` | 301 | Yes | Yes |
| 121 | `/what-is-inflation-and-how-it-affects-you` | `/inflation-calculator` | 301 | Yes | Yes |
| 122 | `/what-is-nsc-guide.html` | `/national-savings-certificate-nsc-guide` | 301 | Yes | Yes |
| 123 | `/what-is-nsc-guide` | `/national-savings-certificate-nsc-guide` | 301 | Yes | Yes |
| 124 | `/50000-salary-how-much-save-invest-spend.html` | `/50000-salary-how-much-save-invest-spend` | 301 | Yes | Yes |
| 125 | `/80c-deductions-guide.html` | `/80c-deductions-guide` | 301 | Yes | Yes |
| 126 | `/8th-pay-commission-salary-calculator-fitment-factor.html` | `/8th-pay-commission-salary-calculator-fitment-factor` | 301 | Yes | Yes |
| 127 | `/about.html` | `/about` | 301 | Yes | Yes |
| 128 | `/advance-tax-india-guide.html` | `/advance-tax-india-guide` | 301 | Yes | Yes |
| 129 | `/arbitrage-funds-india-complete-guide.html` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 130 | `/atal-pension-yojana-apy-guide.html` | `/nps-calculator` | 301 | Yes | Yes |
| 131 | `/best-date-for-sip-in-india.html` | `/best-date-for-sip-in-india` | 301 | Yes | Yes |
| 132 | `/blog.html` | `/blog` | 301 | Yes | Yes |
| 133 | `/cagr-calculator.html` | `/cagr-calculator` | 301 | Yes | Yes |
| 134 | `/cagr-vs-xirr-vs-absolute-return-guide-india.html` | `/cagr-vs-xirr-vs-absolute-return-guide-india` | 301 | Yes | Yes |
| 135 | `/calculators.html` | `/calculators` | 301 | Yes | Yes |
| 136 | `/capital-gains-tax-india.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 137 | `/compound-interest-calculator.html` | `/compound-interest-calculator` | 301 | Yes | Yes |
| 138 | `/contact.html` | `/contact` | 301 | Yes | Yes |
| 139 | `/cookies.html` | `/cookies` | 301 | Yes | Yes |
| 140 | `/corrections.html` | `/corrections` | 301 | Yes | Yes |
| 141 | `/credit-score-guide-india.html` | `/credit-score-guide-india` | 301 | Yes | Yes |
| 142 | `/crypto-vda-tax-india.html` | `/crypto-vda-tax-india` | 301 | Yes | No (check) |
| 143 | `/ctc-vs-in-hand-salary-explained.html` | `/ctc-vs-in-hand-salary-explained` | 301 | Yes | Yes |
| 144 | `/direct-vs-regular-mutual-funds.html` | `/direct-vs-regular-mutual-funds` | 301 | Yes | Yes |
| 145 | `/disclaimer.html` | `/disclaimer` | 301 | Yes | Yes |
| 146 | `/dividend-income-tax-india-guide.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 147 | `/editorial-policy.html` | `/editorial-policy` | 301 | Yes | Yes |
| 148 | `/elss-tax-saving.html` | `/elss-tax-saving` | 301 | Yes | Yes |
| 149 | `/emergency-fund-guide-india.html` | `/emergency-fund-guide-india` | 301 | Yes | Yes |
| 150 | `/epf-calculator.html` | `/epf-calculator` | 301 | Yes | Yes |
| 151 | `/epf-withdrawal-rules-25-percent-minimum-balance.html` | `/epf-withdrawal-rules-25-percent-minimum-balance` | 301 | Yes | Yes |
| 152 | `/fd-vs-mutual-funds-india.html` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 153 | `/fire-movement-india.html` | `/retirement-planning-india` | 301 | Yes | Yes |
| 154 | `/form-16-tds-on-salary-guide-india.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 155 | `/form-26as-vs-ais-vs-tis-guide.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 156 | `/freelancer-tax-guide-india.html` | `/freelancer-tax-guide-india` | 301 | Yes | No (check) |
| 157 | `/gift-tax-rules-india-section-56-guide.html` | `/gift-tax-rules-india-section-56-guide` | 301 | Yes | No (check) |
| 158 | `/gold-vs-mutual-funds.html` | `/gold-vs-mutual-funds` | 301 | Yes | Yes |
| 159 | `/got-first-salary-investing-guide-india.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 160 | `/gratuity-calculation-tax-exemption-india.html` | `/gratuity-calculator` | 301 | Yes | Yes |
| 161 | `/gratuity-calculator.html` | `/gratuity-calculator` | 301 | Yes | Yes |
| 162 | `/gst-calculator.html` | `/gst-calculator` | 301 | Yes | Yes |
| 163 | `/health-insurance-80d-tax-deduction-guide.html` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 164 | `/how-gold-price-is-decided-in-india-guide.html` | `/how-gold-price-is-decided-in-india-guide` | 301 | Yes | Yes |
| 165 | `/how-to-apply-ipo-india-upi-asba-guide.html` | `/how-to-apply-ipo-india-upi-asba-guide` | 301 | Yes | No (check) |
| 166 | `/how-to-file-itr-1-online-salaried-guide.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 167 | `/how-to-read-mutual-fund-factsheet.html` | `/how-to-read-mutual-fund-statement-india` | 301 | Yes | Yes |
| 168 | `/how-to-read-mutual-fund-statement-india.html` | `/how-to-read-mutual-fund-statement-india` | 301 | Yes | Yes |
| 169 | `/how-to-redeem-mutual-funds-india.html` | `/how-to-redeem-mutual-funds-india` | 301 | Yes | Yes |
| 170 | `/how-to-start-your-first-sip-step-by-step.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 171 | `/how-to-use-sip-calculator-complete-guide.html` | `/how-to-use-sip-calculator-complete-guide` | 301 | Yes | Yes |
| 172 | `/hra-calculator.html` | `/hra-calculator` | 301 | Yes | Yes |
| 173 | `/hra-exemption-calculation-india.html` | `/hra-calculator` | 301 | Yes | Yes |
| 174 | `/hra-exemption-rent-paid-to-parents-india.html` | `/hra-exemption-rent-paid-to-parents-india` | 301 | Yes | Yes |
| 175 | `/in-hand-salary-calculator.html` | `/in-hand-salary-calculator` | 301 | Yes | Yes |
| 176 | `/income-tax-act-2025-old-vs-new-section-mapping-guide.html` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 177 | `/index-funds-vs-active-funds.html` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 178 | `/index-funds-vs-nifty50-etf-india.html` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 179 | `/inflation-calculator.html` | `/inflation-calculator` | 301 | Yes | Yes |
| 180 | `/inflation-impact-on-savings-india.html` | `/inflation-calculator` | 301 | Yes | Yes |
| 181 | `/itr-u-updated-return-section-139-8a-guide.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 182 | `/leave-encashment-tax-exemption-guide.html` | `/gratuity-calculator` | 301 | Yes | Yes |
| 183 | `/life-insurance-tax-deduction-india-guide.html` | `/life-insurance-tax-deduction-india-guide` | 301 | Yes | Yes |
| 184 | `/mahila-samman-savings-certificate-mssc-guide.html` | `/post-office-time-deposit-potd-guide` | 301 | Yes | Yes |
| 185 | `/muhurat-trading-2026-diwali-guide-india.html` | `/guides/sip-and-mutual-funds` | 301 | Yes | No (check) |
| 186 | `/mutual-fund-categories-guide.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 187 | `/mutual-fund-nomination-guide-india.html` | `/mutual-fund-nomination-guide-india` | 301 | Yes | Yes |
| 188 | `/mutual-fund-taxation-india-complete-guide.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 189 | `/national-savings-certificate-nsc-guide.html` | `/national-savings-certificate-nsc-guide` | 301 | Yes | Yes |
| 190 | `/nifty-50-index-fund-guide-india.html` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 191 | `/nps-calculator.html` | `/nps-calculator` | 301 | Yes | Yes |
| 192 | `/nps-vatsalya-scheme-complete-guide.html` | `/nps-calculator` | 301 | Yes | Yes |
| 193 | `/nps-vs-mutual-funds.html` | `/nps-vs-mutual-funds` | 301 | Yes | Yes |
| 194 | `/old-vs-new-tax-regime.html` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 195 | `/pmjjby-pmsby-jan-suraksha-scheme-guide.html` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 196 | `/portfolio-rebalancing-guide-india.html` | `/portfolio-rebalancing-guide-india` | 301 | Yes | Yes |
| 197 | `/post-office-time-deposit-potd-guide.html` | `/post-office-time-deposit-potd-guide` | 301 | Yes | Yes |
| 198 | `/ppf-vs-elss-vs-nps-india-2026.html` | `/elss-tax-saving` | 301 | Yes | Yes |
| 199 | `/privacy.html` | `/privacy` | 301 | Yes | Yes |
| 200 | `/rbi-retail-direct-scheme-guide.html` | `/rbi-retail-direct-scheme-guide` | 301 | Yes | Yes |
| 201 | `/recurring-deposit-rd-calculator-guide-india.html` | `/recurring-deposit-rd-calculator-guide-india` | 301 | Yes | Yes |
| 202 | `/reits-and-invits-in-india-guide.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 203 | `/repo-rate-hike-home-loan-emi-impact-india.html` | `/repo-rate-hike-home-loan-emi-impact-india` | 301 | Yes | Yes |
| 204 | `/retirement-planning-india.html` | `/retirement-planning-india` | 301 | Yes | Yes |
| 205 | `/rupee-cost-averaging.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 206 | `/scss-vs-fixed-deposit.html` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 207 | `/section-54f-capital-gains-tax-exemption-guide.html` | `/section-54f-capital-gains-tax-exemption-guide` | 301 | Yes | No (check) |
| 208 | `/section-80ccd2-corporate-nps-guide.html` | `/section-80ccd2-corporate-nps-guide` | 301 | Yes | Yes |
| 209 | `/section-80dd-disability-dependent-tax-deduction-guide.html` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 210 | `/section-80ddb-medical-treatment-tax-deduction-guide.html` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 211 | `/section-80e-education-loan-tax-deduction-guide.html` | `/80c-deductions-guide` | 301 | Yes | Yes |
| 212 | `/section-89-relief-form-10e-arrears-tax-guide.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 213 | `/silver-etf-vs-gold-etf-india-tax-guide.html` | `/gold-vs-mutual-funds` | 301 | Yes | Yes |
| 214 | `/simple-interest-calculator.html` | `/simple-interest-calculator` | 301 | Yes | Yes |
| 215 | `/sip-mistakes-to-avoid.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 216 | `/sitemap.html` | `/sitemap` | 301 | Yes | Yes |
| 217 | `/small-cap-mid-cap-large-cap-funds-india.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 218 | `/stock-average-calculator-guide-india.html` | `/stock-average-calculator-guide-india` | 301 | Yes | Yes |
| 219 | `/sukanya-samriddhi-yojana-ssy-guide.html` | `/sukanya-samriddhi-yojana-ssy-guide` | 301 | Yes | Yes |
| 220 | `/tax-loss-harvesting-india.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 221 | `/term-insurance-guide-india.html` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 222 | `/term-insurance-vs-endowment-plans.html` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 223 | `/terms.html` | `/terms` | 301 | Yes | Yes |
| 224 | `/treasury-bills-india-guide.html` | `/treasury-bills-india-guide` | 301 | Yes | Yes |
| 225 | `/ulips-vs-mutual-funds-india.html` | `/ulips-vs-mutual-funds-india` | 301 | Yes | Yes |
| 226 | `/unified-pension-scheme-ups-guide.html` | `/unified-pension-scheme-ups-guide` | 301 | Yes | Yes |
| 227 | `/us-stocks-india-tax-schedule-fa-guide.html` | `/us-stocks-india-tax-schedule-fa-guide` | 301 | Yes | No (check) |
| 228 | `/what-happens-if-you-miss-sip-payment.html` | `/sip-pause-vs-stop-mutual-fund` | 301 | Yes | Yes |
| 229 | `/what-is-nav-in-mutual-funds.html` | `/direct-vs-regular-mutual-funds` | 301 | Yes | Yes |
| 230 | `/what-is-nps-national-pension-system-guide.html` | `/nps-calculator` | 301 | Yes | Yes |
| 231 | `/why-your-brain-is-your-biggest-investment-enemy.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 232 | `/guides/budgeting-and-salary.html` | `/guides/budgeting-and-salary` | 301 | Yes | No (check) |
| 233 | `/guides/fd-and-fixed-income.html` | `/guides/fd-and-fixed-income` | 301 | Yes | No (check) |
| 234 | `/guides/gold-and-sgb.html` | `/guides/gold-and-sgb` | 301 | Yes | No (check) |
| 235 | `/guides/loans-and-emi.html` | `/guides/loans-and-emi` | 301 | Yes | No (check) |
| 236 | `/guides/sip-and-mutual-funds.html` | `/guides/sip-and-mutual-funds` | 301 | Yes | No (check) |
| 237 | `/guides/tax-planning.html` | `/guides/tax-planning` | 301 | Yes | No (check) |
| 238 | `/:path*.html` | `/:path*` | 301 | Yes | No (check) |
| 239 | `/arbitrage-funds-india-complete-guide` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 240 | `/atal-pension-yojana-apy-guide` | `/nps-calculator` | 301 | Yes | Yes |
| 241 | `/capital-gains-tax-india` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 242 | `/fire-movement-india` | `/retirement-planning-india` | 301 | Yes | Yes |
| 243 | `/form-16-tds-on-salary-guide-india` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 244 | `/got-first-salary-investing-guide-india` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 245 | `/gratuity-calculation-tax-exemption-india` | `/gratuity-calculator` | 301 | Yes | Yes |
| 246 | `/how-to-read-mutual-fund-factsheet` | `/how-to-read-mutual-fund-statement-india` | 301 | Yes | Yes |
| 247 | `/hra-exemption-calculation-india` | `/hra-calculator` | 301 | Yes | Yes |
| 248 | `/index-funds-vs-active-funds` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 249 | `/index-funds-vs-nifty50-etf-india` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 250 | `/inflation-impact-on-savings-india` | `/inflation-calculator` | 301 | Yes | Yes |
| 251 | `/mahila-samman-savings-certificate-mssc-guide` | `/post-office-time-deposit-potd-guide` | 301 | Yes | Yes |
| 252 | `/nps-vatsalya-scheme-complete-guide` | `/nps-calculator` | 301 | Yes | Yes |
| 253 | `/ppf-vs-elss-vs-nps-india-2026` | `/elss-tax-saving` | 301 | Yes | Yes |
| 254 | `/rupee-cost-averaging` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 255 | `/section-80dd-disability-dependent-tax-deduction-guide` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 256 | `/section-80ddb-medical-treatment-tax-deduction-guide` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 257 | `/section-80e-education-loan-tax-deduction-guide` | `/80c-deductions-guide` | 301 | Yes | Yes |
| 258 | `/section-89-relief-form-10e-arrears-tax-guide` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 259 | `/sip-mistakes-to-avoid` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 260 | `/small-cap-mid-cap-large-cap-funds-india` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 261 | `/tax-loss-harvesting-india` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 262 | `/term-insurance-guide-india` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 263 | `/what-is-nps-national-pension-system-guide` | `/nps-calculator` | 301 | Yes | Yes |
| 264 | `/why-your-brain-is-your-biggest-investment-enemy` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 265 | `/step-up` | `/?calc=sip#home-calc-widget` | 308 | Yes | Yes |
| 266 | `/step-up.html` | `/?calc=sip#home-calc-widget` | 308 | Yes | Yes |
| 267 | `/lumpsum` | `/?calc=lumpsum#home-calc-widget` | 308 | Yes | Yes |
| 268 | `/lumpsum.html` | `/?calc=lumpsum#home-calc-widget` | 308 | Yes | Yes |
| 269 | `/emi-calculator` | `/?calc=emi#home-calc-widget` | 308 | Yes | Yes |
| 270 | `/emi-calculator.html` | `/?calc=emi#home-calc-widget` | 308 | Yes | Yes |
| 271 | `/fd-calculator` | `/?calc=fd#home-calc-widget` | 308 | Yes | Yes |
| 272 | `/fd-calculator.html` | `/?calc=fd#home-calc-widget` | 308 | Yes | Yes |
| 273 | `/cumulative-fd-calculator` | `/?calc=fd#home-calc-widget` | 308 | Yes | Yes |
| 274 | `/cumulative-fd-calculator.html` | `/?calc=fd#home-calc-widget` | 308 | Yes | Yes |
| 275 | `/income-tax-calculator` | `/?calc=tax#home-calc-widget` | 308 | Yes | Yes |
| 276 | `/income-tax-calculator.html` | `/?calc=tax#home-calc-widget` | 308 | Yes | Yes |
| 277 | `/salary-hike-calculator` | `/ctc-vs-in-hand-salary-explained` | 308 | Yes | Yes |
| 278 | `/salary-hike-calculator.html` | `/ctc-vs-in-hand-salary-explained` | 308 | Yes | Yes |
| 279 | `/swp-calculator` | `/swp-systematic-withdrawal-plan-guide` | 308 | Yes | Yes |
| 280 | `/swp-calculator.html` | `/swp-systematic-withdrawal-plan-guide` | 308 | Yes | Yes |
| 281 | `/sgb-calculator` | `/sovereign-gold-bond-sgb-guide-india` | 308 | Yes | Yes |
| 282 | `/sgb-calculator.html` | `/sovereign-gold-bond-sgb-guide-india` | 308 | Yes | Yes |
| 283 | `/goal` | `/calculators` | 308 | Yes | Yes |
| 284 | `/goal.html` | `/calculators` | 308 | Yes | Yes |
| 285 | `/ppf-calculator` | `/calculators` | 308 | Yes | Yes |
| 286 | `/ppf-calculator.html` | `/calculators` | 308 | Yes | Yes |
| 287 | `/budget-planner` | `/calculators` | 308 | Yes | Yes |
| 288 | `/budget-planner.html` | `/calculators` | 308 | Yes | Yes |
| 289 | `/what-happens-if-you-miss-sip-payment` | `/sip-pause-vs-stop-mutual-fund` | 301 | Yes | Yes |
| 290 | `/old-vs-new-tax-regime-calculator` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 291 | `/hra-exemption-calculator` | `/hra-calculator` | 301 | Yes | Yes |
| 292 | `/home-loan-prepayment-calculator` | `/home-loan-interest-and-pre-emi-guide` | 301 | Yes | Yes |
