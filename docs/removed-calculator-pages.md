# Removed Legacy Calculator Pages

The following 13 legacy calculator HTML files (restored from old git history in `97928c2`) were removed from the build on branch `fix/calculator-pages` because they had broken/missing CSS, non-responsive layouts, duplicate cookie banners, and JS bugs.

Temporary single-hop 302 redirects are configured in `vercel.json` so none of these URLs return a 404 until rebuilt pages are ready.

| Removed File | Temporary Redirect Target |
|---|---|
| `lumpsum.html` | `/?calc=lumpsum` |
| `step-up.html` | `/?calc=sip` |
| `goal.html` | `/calculators` |
| `emi-calculator.html` | `/?calc=emi` |
| `fd-calculator.html` | `/?calc=fd` |
| `cumulative-fd-calculator.html` | `/calculators` |
| `rd-calculator.html` | `/calculators` |
| `swp-calculator.html` | `/calculators` |
| `income-tax-calculator.html` | `/?calc=tax` |
| `ppf-calculator.html` | `/calculators` |
| `budget-planner.html` | `/calculators` |
| `salary-hike-calculator.html` | `/calculators` |
| `sgb-calculator.html` | `/calculators` |
