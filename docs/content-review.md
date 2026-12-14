# Content Fact-Check Review List

| Page | Statement | Source | Verify At |
|---|---|---|---|
| `index.html` (SIP) | SIP future value uses beginning-of-period compounding with monthly rate `r = annualRate / 12 / 100` | `calc-core.js` (`calcSIP`) | `amfiindia.com` |
| `index.html` (SIP) | Annual step-up increases the monthly instalment once every 12 months | `calc-core.js` (`calcSIP`) | `amfiindia.com` |
| `emi-calculator.html` | Monthly EMI uses reducing-balance formula `P * r * (1+r)^n / ((1+r)^n - 1)` | `calc-core.js` (`calcEMI`) | `rbi.org.in` |
| `income-tax-calculator.html` | New Regime and Old Regime slabs, standard deduction, and 4% Health & Education Cess | `rates.js` / `calc-core.js` (`calcIncomeTax`) | `incometax.gov.in` |
