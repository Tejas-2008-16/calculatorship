# Research: mutual-fund-taxation-india-complete-guide
Checked on: 2026-12-05

## Facts Table
| Fact | Value | Source URL | As of / Valid Until |
| :--- | :--- | :--- | :--- |
| Equity fund definition | >= 65% in domestic equities | https://www.incometaxindia.gov.in/Pages/acts/income-tax-act.aspx | 2026-12-05 |
| Equity STCG holding period | 12 months or less | https://www.incometaxindia.gov.in/Pages/acts/income-tax-act.aspx | 2026-12-05 |
| Equity STCG tax rate | 20% under Section 111A | https://www.incometaxindia.gov.in/Pages/acts/income-tax-act.aspx | 2026-12-05 |
| Equity LTCG holding period | More than 12 months | https://www.incometaxindia.gov.in/Pages/acts/income-tax-act.aspx | 2026-12-05 |
| Equity LTCG tax rate | 12.5% above Rs 1.25 lakh/FY (no indexation) | https://www.incometaxindia.gov.in/Pages/acts/income-tax-act.aspx | 2026-12-05 |
| Specified Mutual Fund (Section 50AA) | <= 35% in domestic equities, acquired >= Apr 1, 2023 | https://www.incometaxindia.gov.in/Pages/acts/income-tax-act.aspx | 2026-12-05 |
| Debt fund (post-Apr 2023) tax | Always STCG, taxed at slab rate | https://www.amfiindia.com/investor-corner/knowledge-center/tax-corner.html | 2026-12-05 |
| Other/Hybrid (35%-65% equity) LTCG | > 24 months @ 12.5% without indexation | https://www.incometaxindia.gov.in/Pages/acts/income-tax-act.aspx | 2026-12-05 |
| Health & Education Cess | 4% on income tax + surcharge | https://www.incometaxindia.gov.in/Pages/acts/income-tax-act.aspx | 2026-12-05 |
| Surcharge cap on LTCG/STCG | Capped at 15% for 111A, 112, 112A | https://www.incometax.gov.in/ | 2026-12-05 |
| FIFO rule | First-In, First-Out per folio/demat | https://www.sebi.gov.in/ | 2026-12-05 |
| Dividend (IDCW) taxation | Taxed at slab rate; 10% TDS above Rs 5,000/FY | https://www.amfiindia.com/investor-corner/knowledge-center/tax-corner.html | 2026-12-05 |

## Content Gaps
1. Worked FIFO redemption example mixing LTCG and STCG lots. 2. Clear table of Equity vs Debt (50AA) vs 35-65% Hybrid. 3. 15% surcharge cap on capital gains.

## Planned Outline (8+ H2s, >=130 words each)
- How are mutual fund redemptions taxed in India?
- What are the capital gains tax rates for equity mutual funds?
- How are debt mutual funds taxed under Section 50AA?
- How are hybrid and other mutual funds (35% to 65% equity) taxed?
- How does the FIFO rule work when redeeming SIP units?
- Worked examples: FIFO redemption, debt fund slab tax, and LTCG exemption
- How are IDCW (dividends) and switches taxed?
- Frequently Asked Questions

## Worked Examples (Python-Verified)
`	ext
FIFO: Lot 1 (1000 units @ Rs 100, 18m) + Lot 2 (1000 units @ Rs 120, 6m). Redeem 1500 @ Rs 150 -> LTCG Rs 50,000 (exempt within Rs 1.25L) + STCG Rs 15,000 @ 20% + 4% cess = Rs 3,120.
`

## Owner to-do
- Review worked examples and verify any personal anecdotes if desired.
