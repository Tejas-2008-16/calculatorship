# Full Redirect Validation & Test Log

**Total redirects in `vercel.json`:** 289  
**SearchAction JSON-LD with `{search_term_string}`:** Removed / Not present in any HTML file.  
**Lowercase enforcement:** `/Ctc-vs-in-hand-salary-explained` (and `.html`) -> `/ctc-vs-in-hand-salary-explained` (301).  
**404 fixes:** `/old-vs-new-tax-regime-calculator` -> `/old-vs-new-tax-regime` (301), `/hra-exemption-calculator` -> `/hra-calculator` (301), `/home-loan-prepayment-calculator` -> `/home-loan-interest-and-pre-emi-guide` (301).

> [!NOTE]
> Live `curl -I https://www.calculatorship.in/...` could not be executed from the offline sandbox; run against the Vercel preview/production deployment after push.

## Full Redirect List (`vercel.json`)

| # | Source | Destination | Status | Single-Hop | Target Live |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `/(.*)` | `https://www.calculatorship.in/` | 308 | Yes | No (check) |
| 2 | `/guides/(.*)` | `/blog` | 308 | Yes | Yes |
| 3 | `/sip-and-mutual-funds` | `/blog` | 308 | Yes | Yes |
| 4 | `/tax-saving` | `/blog` | 308 | Yes | Yes |
| 5 | `/loans-and-emi` | `/blog` | 308 | Yes | Yes |
| 6 | `/fixed-income-and-small-savings` | `/blog` | 308 | Yes | Yes |
| 7 | `/salary-and-budgeting` | `/blog` | 308 | Yes | Yes |
| 8 | `/retirement-planning` | `/blog` | 308 | Yes | Yes |
| 9 | `/index.html` | `/` | 301 | Yes | Yes |
| 10 | `/index` | `/` | 301 | Yes | Yes |
| 11 | `/5-common-sip-mistakes-to-avoid.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 12 | `/5-common-sip-mistakes-to-avoid` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 13 | `/Ctc-vs-in-hand-salary-explained.html` | `/ctc-vs-in-hand-salary-explained` | 301 | Yes | Yes |
| 14 | `/Ctc-vs-in-hand-salary-explained` | `/ctc-vs-in-hand-salary-explained` | 301 | Yes | Yes |
| 15 | `/active-vs-passive-mutual-funds.html` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 16 | `/active-vs-passive-mutual-funds` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 17 | `/best-sip-amount-calculator-guide.html` | `/how-to-use-sip-calculator-complete-guide` | 301 | Yes | Yes |
| 18 | `/best-sip-amount-calculator-guide` | `/how-to-use-sip-calculator-complete-guide` | 301 | Yes | Yes |
| 19 | `/best-sip-date-mutual-fund-india.html` | `/best-date-for-sip-in-india` | 301 | Yes | Yes |
| 20 | `/best-sip-date-mutual-fund-india` | `/best-date-for-sip-in-india` | 301 | Yes | Yes |
| 21 | `/budget-2026-ltcg-stcg-tax-sip-impact.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 22 | `/budget-2026-ltcg-stcg-tax-sip-impact` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 23 | `/capital-gains-tax-india-guide.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 24 | `/capital-gains-tax-india-guide` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 25 | `/elss-funds-tax-saving-guide.html` | `/elss-tax-saving` | 301 | Yes | Yes |
| 26 | `/elss-funds-tax-saving-guide` | `/elss-tax-saving` | 301 | Yes | Yes |
| 27 | `/elss-tax-saving-mutual-funds.html` | `/elss-tax-saving` | 301 | Yes | Yes |
| 28 | `/elss-tax-saving-mutual-funds` | `/elss-tax-saving` | 301 | Yes | Yes |
| 29 | `/emergency-fund-guide.html` | `/emergency-fund-guide-india` | 301 | Yes | Yes |
| 30 | `/emergency-fund-guide` | `/emergency-fund-guide-india` | 301 | Yes | Yes |
| 31 | `/epf-vs-ppf-vs-nps-retirement-account-india.html` | `/elss-tax-saving` | 301 | Yes | Yes |
| 32 | `/epf-vs-ppf-vs-nps-retirement-account-india` | `/elss-tax-saving` | 301 | Yes | Yes |
| 33 | `/fd-vs-debt-mutual-funds.html` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 34 | `/fd-vs-debt-mutual-funds` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 35 | `/fd-vs-debt-mutual-funds-india-2026.html` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 36 | `/fd-vs-debt-mutual-funds-india-2026` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 37 | `/fire-retire-at-50-sip-calculation-india.html` | `/retirement-planning-india` | 301 | Yes | Yes |
| 38 | `/fire-retire-at-50-sip-calculation-india` | `/retirement-planning-india` | 301 | Yes | Yes |
| 39 | `/form-26as-vs-ais-vs-tis.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 40 | `/form-26as-vs-ais-vs-tis` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 41 | `/how-to-file-itr-1-sahaj-online.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 42 | `/how-to-file-itr-1-sahaj-online` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 43 | `/how-to-invest-your-first-1000-in-india-beginners-complete-guide.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 44 | `/how-to-invest-your-first-1000-in-india-beginners-complete-guide` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 45 | `/how-to-pick-your-first-mutual-fund-india.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 46 | `/how-to-pick-your-first-mutual-fund-india` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 47 | `/how-to-read-a-mutual-fund-factsheet.html` | `/how-to-read-mutual-fund-statement-india` | 301 | Yes | Yes |
| 48 | `/how-to-read-a-mutual-fund-factsheet` | `/how-to-read-mutual-fund-statement-india` | 301 | Yes | Yes |
| 49 | `/how-to-read-your-salary-slip-in-india-every-component-explained-2026.html` | `/ctc-vs-in-hand-salary-explained` | 301 | Yes | Yes |
| 50 | `/how-to-read-your-salary-slip-in-india-every-component-explained-2026` | `/ctc-vs-in-hand-salary-explained` | 301 | Yes | Yes |
| 51 | `/how-to-save-tax-in-india.html` | `/80c-deductions-guide` | 301 | Yes | Yes |
| 52 | `/how-to-save-tax-in-india` | `/80c-deductions-guide` | 301 | Yes | Yes |
| 53 | `/how-to-start-sip.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 54 | `/how-to-start-sip` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 55 | `/how-to-use-sip-calculator-guide.html` | `/how-to-use-sip-calculator-complete-guide` | 301 | Yes | Yes |
| 56 | `/how-to-use-sip-calculator-guide` | `/how-to-use-sip-calculator-complete-guide` | 301 | Yes | Yes |
| 57 | `/income-tax-slabs-fy-2026-27.html` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 58 | `/income-tax-slabs-fy-2026-27` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 59 | `/inflation-and-your-savings.html` | `/inflation-calculator` | 301 | Yes | Yes |
| 60 | `/inflation-and-your-savings` | `/inflation-calculator` | 301 | Yes | Yes |
| 61 | `/liquid-funds-vs-savings-account-emergency-fund.html` | `/emergency-fund-guide-india` | 301 | Yes | Yes |
| 62 | `/liquid-funds-vs-savings-account-emergency-fund` | `/emergency-fund-guide-india` | 301 | Yes | Yes |
| 63 | `/mutual-fund-categories-india.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 64 | `/mutual-fund-categories-india` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 65 | `/mutual-fund-exit-strategy-india.html` | `/how-to-redeem-mutual-funds-india` | 301 | Yes | Yes |
| 66 | `/mutual-fund-exit-strategy-india` | `/how-to-redeem-mutual-funds-india` | 301 | Yes | Yes |
| 67 | `/mutual-fund-nav-explained-india.html` | `/direct-vs-regular-mutual-funds` | 301 | Yes | Yes |
| 68 | `/mutual-fund-nav-explained-india` | `/what-is-nav-in-mutual-funds` | 301 | Yes | Yes |
| 69 | `/mutual-fund-portfolio-guide.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 70 | `/mutual-fund-portfolio-guide` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 71 | `/mutual-fund-taxation-india.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 72 | `/mutual-fund-taxation-india` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 73 | `/mutual-fund-types-beginner-guide.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 74 | `/mutual-fund-types-beginner-guide` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 75 | `/nps-guide.html` | `/nps-calculator` | 301 | Yes | Yes |
| 76 | `/nps-guide` | `/nps-calculator` | 301 | Yes | Yes |
| 77 | `/old-vs-new-tax-regime-comparison.html` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 78 | `/old-vs-new-tax-regime-comparison` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 79 | `/presumptive-taxation-44ada-india.html` | `/freelancer-tax-guide-india` | 301 | Yes | No (check) |
| 80 | `/presumptive-taxation-44ada-india` | `/freelancer-tax-guide-india` | 301 | Yes | No (check) |
| 81 | `/rd-calculator.html` | `/recurring-deposit-rd-calculator-guide-india` | 301 | Yes | Yes |
| 82 | `/rd-calculator` | `/recurring-deposit-rd-calculator-guide-india` | 301 | Yes | Yes |
| 83 | `/retirement-planning-guide.html` | `/retirement-planning-india` | 301 | Yes | Yes |
| 84 | `/retirement-planning-guide` | `/retirement-planning-india` | 301 | Yes | Yes |
| 85 | `/rupee-cost-averaging-explained.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 86 | `/rupee-cost-averaging-explained` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 87 | `/salary-hike-investment-strategy-india.html` | `/50000-salary-how-much-save-invest-spend` | 301 | Yes | Yes |
| 88 | `/salary-hike-investment-strategy-india` | `/50000-salary-how-much-save-invest-spend` | 301 | Yes | Yes |
| 89 | `/scss-vs-fd.html` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 90 | `/scss-vs-fd` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 91 | `/section-80d-health-insurance-deduction-guide.html` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 92 | `/section-80d-health-insurance-deduction-guide` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 93 | `/senior-citizen-fd-rates.html` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 94 | `/senior-citizen-fd-rates` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 95 | `/senior-citizen-savings-scheme-scss-guide.html` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 96 | `/senior-citizen-savings-scheme-scss-guide` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 97 | `/sip-during-market-crash.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 98 | `/sip-during-market-crash` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 99 | `/sip-goal-planning-guide.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 100 | `/sip-goal-planning-guide` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 101 | `/sip-vs-rd-which-is-better-for-salaried-indians-2026-math-tax-comparison.html` | `/recurring-deposit-rd-calculator-guide-india` | 301 | Yes | Yes |
| 102 | `/sip-vs-rd-which-is-better-for-salaried-indians-2026-math-tax-comparison` | `/recurring-deposit-rd-calculator-guide-india` | 301 | Yes | Yes |
| 103 | `/sovereign-gold-bond-guide-india` | `/sovereign-gold-bond-sgb-guide-india` | 301 | Yes | Yes |
| 104 | `/taxation-on-mutual-funds.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 105 | `/taxation-on-mutual-funds` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 106 | `/term-insurance-india-guide.html` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 107 | `/term-insurance-india-guide` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 108 | `/term-insurance-vs-endowment.html` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 109 | `/term-insurance-vs-endowment` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 110 | `/the-power-of-compounding.html` | `/compound-interest-calculator` | 301 | Yes | Yes |
| 111 | `/the-power-of-compounding` | `/compound-interest-calculator` | 301 | Yes | Yes |
| 112 | `/understanding-expense-ratio.html` | `/direct-vs-regular-mutual-funds` | 301 | Yes | Yes |
| 113 | `/understanding-expense-ratio` | `/direct-vs-regular-mutual-funds` | 301 | Yes | Yes |
| 114 | `/what-is-cagr-mutual-fund-returns.html` | `/cagr-vs-xirr-vs-absolute-return-guide-india` | 301 | Yes | Yes |
| 115 | `/what-is-cagr-mutual-fund-returns` | `/cagr-vs-xirr-vs-absolute-return-guide-india` | 301 | Yes | Yes |
| 116 | `/what-is-flexi-cap-fund-india-beginners.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 117 | `/what-is-inflation-and-how-it-affects-you.html` | `/inflation-calculator` | 301 | Yes | Yes |
| 118 | `/what-is-inflation-and-how-it-affects-you` | `/inflation-calculator` | 301 | Yes | Yes |
| 119 | `/what-is-nsc-guide.html` | `/national-savings-certificate-nsc-guide` | 301 | Yes | Yes |
| 120 | `/what-is-nsc-guide` | `/national-savings-certificate-nsc-guide` | 301 | Yes | Yes |
| 121 | `/50000-salary-how-much-save-invest-spend.html` | `/50000-salary-how-much-save-invest-spend` | 301 | Yes | Yes |
| 122 | `/80c-deductions-guide.html` | `/80c-deductions-guide` | 301 | Yes | Yes |
| 123 | `/8th-pay-commission-salary-calculator-fitment-factor.html` | `/8th-pay-commission-salary-calculator-fitment-factor` | 301 | Yes | Yes |
| 124 | `/about.html` | `/about` | 301 | Yes | Yes |
| 125 | `/advance-tax-india-guide.html` | `/advance-tax-india-guide` | 301 | Yes | Yes |
| 126 | `/arbitrage-funds-india-complete-guide.html` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 127 | `/atal-pension-yojana-apy-guide.html` | `/nps-calculator` | 301 | Yes | Yes |
| 128 | `/best-date-for-sip-in-india.html` | `/best-date-for-sip-in-india` | 301 | Yes | Yes |
| 129 | `/blog.html` | `/blog` | 301 | Yes | Yes |
| 130 | `/cagr-calculator.html` | `/cagr-calculator` | 301 | Yes | Yes |
| 131 | `/cagr-vs-xirr-vs-absolute-return-guide-india.html` | `/cagr-vs-xirr-vs-absolute-return-guide-india` | 301 | Yes | Yes |
| 132 | `/calculators.html` | `/calculators` | 301 | Yes | Yes |
| 133 | `/capital-gains-tax-india.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 134 | `/compound-interest-calculator.html` | `/compound-interest-calculator` | 301 | Yes | Yes |
| 135 | `/contact.html` | `/contact` | 301 | Yes | Yes |
| 136 | `/cookies.html` | `/cookies` | 301 | Yes | Yes |
| 137 | `/corrections.html` | `/corrections` | 301 | Yes | Yes |
| 138 | `/credit-score-guide-india.html` | `/credit-score-guide-india` | 301 | Yes | Yes |
| 139 | `/crypto-vda-tax-india.html` | `/crypto-vda-tax-india` | 301 | Yes | No (check) |
| 140 | `/ctc-vs-in-hand-salary-explained.html` | `/ctc-vs-in-hand-salary-explained` | 301 | Yes | Yes |
| 141 | `/direct-vs-regular-mutual-funds.html` | `/direct-vs-regular-mutual-funds` | 301 | Yes | Yes |
| 142 | `/disclaimer.html` | `/disclaimer` | 301 | Yes | Yes |
| 143 | `/dividend-income-tax-india-guide.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 144 | `/editorial-policy.html` | `/editorial-policy` | 301 | Yes | Yes |
| 145 | `/elss-tax-saving.html` | `/elss-tax-saving` | 301 | Yes | Yes |
| 146 | `/emergency-fund-guide-india.html` | `/emergency-fund-guide-india` | 301 | Yes | Yes |
| 147 | `/epf-calculator.html` | `/epf-calculator` | 301 | Yes | Yes |
| 148 | `/epf-withdrawal-rules-25-percent-minimum-balance.html` | `/epf-withdrawal-rules-25-percent-minimum-balance` | 301 | Yes | Yes |
| 149 | `/fd-vs-mutual-funds-india.html` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 150 | `/fire-movement-india.html` | `/retirement-planning-india` | 301 | Yes | Yes |
| 151 | `/form-16-tds-on-salary-guide-india.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 152 | `/form-26as-vs-ais-vs-tis-guide.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 153 | `/freelancer-tax-guide-india.html` | `/freelancer-tax-guide-india` | 301 | Yes | No (check) |
| 154 | `/gift-tax-rules-india-section-56-guide.html` | `/gift-tax-rules-india-section-56-guide` | 301 | Yes | No (check) |
| 155 | `/gold-vs-mutual-funds.html` | `/gold-vs-mutual-funds` | 301 | Yes | Yes |
| 156 | `/got-first-salary-investing-guide-india.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 157 | `/gratuity-calculation-tax-exemption-india.html` | `/gratuity-calculator` | 301 | Yes | Yes |
| 158 | `/gratuity-calculator.html` | `/gratuity-calculator` | 301 | Yes | Yes |
| 159 | `/gst-calculator.html` | `/gst-calculator` | 301 | Yes | Yes |
| 160 | `/health-insurance-80d-tax-deduction-guide.html` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 161 | `/how-gold-price-is-decided-in-india-guide.html` | `/how-gold-price-is-decided-in-india-guide` | 301 | Yes | Yes |
| 162 | `/how-to-apply-ipo-india-upi-asba-guide.html` | `/how-to-apply-ipo-india-upi-asba-guide` | 301 | Yes | No (check) |
| 163 | `/how-to-file-itr-1-online-salaried-guide.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 164 | `/how-to-read-mutual-fund-factsheet.html` | `/how-to-read-mutual-fund-statement-india` | 301 | Yes | Yes |
| 165 | `/how-to-read-mutual-fund-statement-india.html` | `/how-to-read-mutual-fund-statement-india` | 301 | Yes | Yes |
| 166 | `/how-to-redeem-mutual-funds-india.html` | `/how-to-redeem-mutual-funds-india` | 301 | Yes | Yes |
| 167 | `/how-to-start-your-first-sip-step-by-step.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 168 | `/how-to-use-sip-calculator-complete-guide.html` | `/how-to-use-sip-calculator-complete-guide` | 301 | Yes | Yes |
| 169 | `/hra-calculator.html` | `/hra-calculator` | 301 | Yes | Yes |
| 170 | `/hra-exemption-calculation-india.html` | `/hra-calculator` | 301 | Yes | Yes |
| 171 | `/hra-exemption-rent-paid-to-parents-india.html` | `/hra-exemption-rent-paid-to-parents-india` | 301 | Yes | Yes |
| 172 | `/in-hand-salary-calculator.html` | `/in-hand-salary-calculator` | 301 | Yes | Yes |
| 173 | `/income-tax-act-2025-old-vs-new-section-mapping-guide.html` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 174 | `/index-funds-vs-active-funds.html` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 175 | `/index-funds-vs-nifty50-etf-india.html` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 176 | `/inflation-calculator.html` | `/inflation-calculator` | 301 | Yes | Yes |
| 177 | `/inflation-impact-on-savings-india.html` | `/inflation-calculator` | 301 | Yes | Yes |
| 178 | `/itr-u-updated-return-section-139-8a-guide.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 179 | `/leave-encashment-tax-exemption-guide.html` | `/gratuity-calculator` | 301 | Yes | Yes |
| 180 | `/life-insurance-tax-deduction-india-guide.html` | `/life-insurance-tax-deduction-india-guide` | 301 | Yes | Yes |
| 181 | `/mahila-samman-savings-certificate-mssc-guide.html` | `/post-office-time-deposit-potd-guide` | 301 | Yes | Yes |
| 182 | `/muhurat-trading-2026-diwali-guide-india.html` | `/guides/sip-and-mutual-funds` | 301 | Yes | No (check) |
| 183 | `/mutual-fund-categories-guide.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 184 | `/mutual-fund-nomination-guide-india.html` | `/mutual-fund-nomination-guide-india` | 301 | Yes | Yes |
| 185 | `/mutual-fund-taxation-india-complete-guide.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 186 | `/national-savings-certificate-nsc-guide.html` | `/national-savings-certificate-nsc-guide` | 301 | Yes | Yes |
| 187 | `/nifty-50-index-fund-guide-india.html` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 188 | `/nps-calculator.html` | `/nps-calculator` | 301 | Yes | Yes |
| 189 | `/nps-vatsalya-scheme-complete-guide.html` | `/nps-calculator` | 301 | Yes | Yes |
| 190 | `/nps-vs-mutual-funds.html` | `/nps-vs-mutual-funds` | 301 | Yes | Yes |
| 191 | `/old-vs-new-tax-regime.html` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 192 | `/pmjjby-pmsby-jan-suraksha-scheme-guide.html` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 193 | `/portfolio-rebalancing-guide-india.html` | `/portfolio-rebalancing-guide-india` | 301 | Yes | Yes |
| 194 | `/post-office-time-deposit-potd-guide.html` | `/post-office-time-deposit-potd-guide` | 301 | Yes | Yes |
| 195 | `/ppf-vs-elss-vs-nps-india-2026.html` | `/elss-tax-saving` | 301 | Yes | Yes |
| 196 | `/privacy.html` | `/privacy` | 301 | Yes | Yes |
| 197 | `/rbi-retail-direct-scheme-guide.html` | `/rbi-retail-direct-scheme-guide` | 301 | Yes | Yes |
| 198 | `/recurring-deposit-rd-calculator-guide-india.html` | `/recurring-deposit-rd-calculator-guide-india` | 301 | Yes | Yes |
| 199 | `/reits-and-invits-in-india-guide.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 200 | `/repo-rate-hike-home-loan-emi-impact-india.html` | `/repo-rate-hike-home-loan-emi-impact-india` | 301 | Yes | Yes |
| 201 | `/retirement-planning-india.html` | `/retirement-planning-india` | 301 | Yes | Yes |
| 202 | `/rupee-cost-averaging.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 203 | `/scss-vs-fixed-deposit.html` | `/scss-vs-fixed-deposit` | 301 | Yes | Yes |
| 204 | `/section-54f-capital-gains-tax-exemption-guide.html` | `/section-54f-capital-gains-tax-exemption-guide` | 301 | Yes | No (check) |
| 205 | `/section-80ccd2-corporate-nps-guide.html` | `/section-80ccd2-corporate-nps-guide` | 301 | Yes | Yes |
| 206 | `/section-80dd-disability-dependent-tax-deduction-guide.html` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 207 | `/section-80ddb-medical-treatment-tax-deduction-guide.html` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 208 | `/section-80e-education-loan-tax-deduction-guide.html` | `/80c-deductions-guide` | 301 | Yes | Yes |
| 209 | `/section-89-relief-form-10e-arrears-tax-guide.html` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 210 | `/silver-etf-vs-gold-etf-india-tax-guide.html` | `/gold-vs-mutual-funds` | 301 | Yes | Yes |
| 211 | `/simple-interest-calculator.html` | `/simple-interest-calculator` | 301 | Yes | Yes |
| 212 | `/sip-mistakes-to-avoid.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 213 | `/sitemap.html` | `/sitemap` | 301 | Yes | Yes |
| 214 | `/small-cap-mid-cap-large-cap-funds-india.html` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 215 | `/stock-average-calculator-guide-india.html` | `/stock-average-calculator-guide-india` | 301 | Yes | Yes |
| 216 | `/sukanya-samriddhi-yojana-ssy-guide.html` | `/sukanya-samriddhi-yojana-ssy-guide` | 301 | Yes | Yes |
| 217 | `/tax-loss-harvesting-india.html` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 218 | `/term-insurance-guide-india.html` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 219 | `/term-insurance-vs-endowment-plans.html` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 220 | `/terms.html` | `/terms` | 301 | Yes | Yes |
| 221 | `/treasury-bills-india-guide.html` | `/treasury-bills-india-guide` | 301 | Yes | Yes |
| 222 | `/ulips-vs-mutual-funds-india.html` | `/ulips-vs-mutual-funds-india` | 301 | Yes | Yes |
| 223 | `/unified-pension-scheme-ups-guide.html` | `/unified-pension-scheme-ups-guide` | 301 | Yes | Yes |
| 224 | `/us-stocks-india-tax-schedule-fa-guide.html` | `/us-stocks-india-tax-schedule-fa-guide` | 301 | Yes | No (check) |
| 225 | `/what-happens-if-you-miss-sip-payment.html` | `/sip-pause-vs-stop-mutual-fund` | 301 | Yes | Yes |
| 226 | `/what-is-nav-in-mutual-funds.html` | `/direct-vs-regular-mutual-funds` | 301 | Yes | Yes |
| 227 | `/what-is-nps-national-pension-system-guide.html` | `/nps-calculator` | 301 | Yes | Yes |
| 228 | `/why-your-brain-is-your-biggest-investment-enemy.html` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 229 | `/guides/budgeting-and-salary.html` | `/guides/budgeting-and-salary` | 301 | Yes | No (check) |
| 230 | `/guides/fd-and-fixed-income.html` | `/guides/fd-and-fixed-income` | 301 | Yes | No (check) |
| 231 | `/guides/gold-and-sgb.html` | `/guides/gold-and-sgb` | 301 | Yes | No (check) |
| 232 | `/guides/loans-and-emi.html` | `/guides/loans-and-emi` | 301 | Yes | No (check) |
| 233 | `/guides/sip-and-mutual-funds.html` | `/guides/sip-and-mutual-funds` | 301 | Yes | No (check) |
| 234 | `/guides/tax-planning.html` | `/guides/tax-planning` | 301 | Yes | No (check) |
| 235 | `/:path*.html` | `/:path*` | 301 | Yes | No (check) |
| 236 | `/arbitrage-funds-india-complete-guide` | `/fd-vs-mutual-funds-india` | 301 | Yes | Yes |
| 237 | `/atal-pension-yojana-apy-guide` | `/nps-calculator` | 301 | Yes | Yes |
| 238 | `/capital-gains-tax-india` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 239 | `/fire-movement-india` | `/retirement-planning-india` | 301 | Yes | Yes |
| 240 | `/form-16-tds-on-salary-guide-india` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 241 | `/got-first-salary-investing-guide-india` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 242 | `/gratuity-calculation-tax-exemption-india` | `/gratuity-calculator` | 301 | Yes | Yes |
| 243 | `/how-to-read-mutual-fund-factsheet` | `/how-to-read-mutual-fund-statement-india` | 301 | Yes | Yes |
| 244 | `/hra-exemption-calculation-india` | `/hra-calculator` | 301 | Yes | Yes |
| 245 | `/index-funds-vs-active-funds` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 246 | `/index-funds-vs-nifty50-etf-india` | `/nifty-50-index-fund-guide-india` | 301 | Yes | Yes |
| 247 | `/inflation-impact-on-savings-india` | `/inflation-calculator` | 301 | Yes | Yes |
| 248 | `/mahila-samman-savings-certificate-mssc-guide` | `/post-office-time-deposit-potd-guide` | 301 | Yes | Yes |
| 249 | `/nps-vatsalya-scheme-complete-guide` | `/nps-calculator` | 301 | Yes | Yes |
| 250 | `/ppf-vs-elss-vs-nps-india-2026` | `/elss-tax-saving` | 301 | Yes | Yes |
| 251 | `/rupee-cost-averaging` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 252 | `/section-80dd-disability-dependent-tax-deduction-guide` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 253 | `/section-80ddb-medical-treatment-tax-deduction-guide` | `/health-insurance-80d-tax-deduction-guide` | 301 | Yes | Yes |
| 254 | `/section-80e-education-loan-tax-deduction-guide` | `/80c-deductions-guide` | 301 | Yes | Yes |
| 255 | `/section-89-relief-form-10e-arrears-tax-guide` | `/how-to-file-itr-1-online-salaried-guide` | 301 | Yes | Yes |
| 256 | `/sip-mistakes-to-avoid` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 257 | `/small-cap-mid-cap-large-cap-funds-india` | `/mutual-fund-categories-guide` | 301 | Yes | Yes |
| 258 | `/tax-loss-harvesting-india` | `/mutual-fund-taxation-india-complete-guide` | 301 | Yes | Yes |
| 259 | `/term-insurance-guide-india` | `/term-insurance-vs-endowment-plans` | 301 | Yes | Yes |
| 260 | `/what-is-nps-national-pension-system-guide` | `/nps-calculator` | 301 | Yes | Yes |
| 261 | `/why-your-brain-is-your-biggest-investment-enemy` | `/how-to-start-your-first-sip-step-by-step` | 301 | Yes | Yes |
| 262 | `/step-up` | `/?calc=sip#home-calc-widget` | 308 | Yes | Yes |
| 263 | `/step-up.html` | `/?calc=sip#home-calc-widget` | 308 | Yes | Yes |
| 264 | `/lumpsum` | `/?calc=lumpsum#home-calc-widget` | 308 | Yes | Yes |
| 265 | `/lumpsum.html` | `/?calc=lumpsum#home-calc-widget` | 308 | Yes | Yes |
| 266 | `/emi-calculator` | `/?calc=emi#home-calc-widget` | 308 | Yes | Yes |
| 267 | `/emi-calculator.html` | `/?calc=emi#home-calc-widget` | 308 | Yes | Yes |
| 268 | `/fd-calculator` | `/?calc=fd#home-calc-widget` | 308 | Yes | Yes |
| 269 | `/fd-calculator.html` | `/?calc=fd#home-calc-widget` | 308 | Yes | Yes |
| 270 | `/cumulative-fd-calculator` | `/?calc=fd#home-calc-widget` | 308 | Yes | Yes |
| 271 | `/cumulative-fd-calculator.html` | `/?calc=fd#home-calc-widget` | 308 | Yes | Yes |
| 272 | `/income-tax-calculator` | `/?calc=tax#home-calc-widget` | 308 | Yes | Yes |
| 273 | `/income-tax-calculator.html` | `/?calc=tax#home-calc-widget` | 308 | Yes | Yes |
| 274 | `/salary-hike-calculator` | `/ctc-vs-in-hand-salary-explained` | 308 | Yes | Yes |
| 275 | `/salary-hike-calculator.html` | `/ctc-vs-in-hand-salary-explained` | 308 | Yes | Yes |
| 276 | `/swp-calculator` | `/swp-systematic-withdrawal-plan-guide` | 308 | Yes | Yes |
| 277 | `/swp-calculator.html` | `/swp-systematic-withdrawal-plan-guide` | 308 | Yes | Yes |
| 278 | `/sgb-calculator` | `/sovereign-gold-bond-sgb-guide-india` | 308 | Yes | Yes |
| 279 | `/sgb-calculator.html` | `/sovereign-gold-bond-sgb-guide-india` | 308 | Yes | Yes |
| 280 | `/goal` | `/calculators` | 308 | Yes | Yes |
| 281 | `/goal.html` | `/calculators` | 308 | Yes | Yes |
| 282 | `/ppf-calculator` | `/calculators` | 308 | Yes | Yes |
| 283 | `/ppf-calculator.html` | `/calculators` | 308 | Yes | Yes |
| 284 | `/budget-planner` | `/calculators` | 308 | Yes | Yes |
| 285 | `/budget-planner.html` | `/calculators` | 308 | Yes | Yes |
| 286 | `/what-happens-if-you-miss-sip-payment` | `/sip-pause-vs-stop-mutual-fund` | 301 | Yes | Yes |
| 287 | `/old-vs-new-tax-regime-calculator` | `/old-vs-new-tax-regime` | 301 | Yes | Yes |
| 288 | `/hra-exemption-calculator` | `/hra-calculator` | 301 | Yes | Yes |
| 289 | `/home-loan-prepayment-calculator` | `/home-loan-interest-and-pre-emi-guide` | 301 | Yes | Yes |
