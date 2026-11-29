# CONTENT AUDIT — Phase 2

**Audit Date:** 2026-11-29  
**Scope:** 141 content pages (31 calculators/interactive tools + 110 educational articles & category hubs)  
**Full Matrix:** [ARTICLE_QUALITY_MATRIX.csv](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/PROJECT_AUDIT/ARTICLE_QUALITY_MATRIX.csv)

---

## 1. Editorial Classification Summary

| Grade | Meaning | Count | Share |
|---|---|---:|---:|
| **A** | Strong, useful, primary-sourced content | **74** | 52.5% |
| **B** | Useful, requires targeted improvements (sources, persona cleanup, or phrasing) | **52** | 36.9% |
| **C** | Thin or template-heavy (needs expansion, worked math, or research backing) | **11** | 7.8% |
| **D** | Potentially misleading or factually unsafe phrasing (priority fix) | **4** | 2.8% |
| **E** | Obsolete or unnecessary | **0** | 0.0% |

---

## 2. Key Content Quality Findings

### 2.1 Grade D — Potentially Misleading / Factually Unsafe Phrasing (4 Pages)
1. **`sip-pause-vs-stop-mutual-fund.html`:** States *"Existing units remain 100% safe, invested, and compounding in the market during a pause."* Equity/hybrid mutual fund units remain subject to market risk and NAV fluctuations, not "100% safe."
2. **`emi-calculator.html`:** States loan prepayment provides a *"Fixed, risk-free 8.5% post-tax return"* and *"yields the highest guaranteed return."* Interest saved is a guaranteed cost avoidance only if the loan rate remains fixed/unchanged, not an investment "return."
3. **`home-loan-prepayment-vs-sip-strategy.html`:** Uses *"guaranteed, risk-free post-tax return"* to describe home loan interest savings (should be framed as deterministic interest-cost reduction, noting floating-rate resets and liquidity trade-offs).
4. **`debt-free-strategy-india.html`:** Uses *"guarantees an immediate 36% risk-free return"* for paying down credit card debt (should be framed as avoiding 36%+ p.a. compounding finance charges).

### 2.2 Loose `"risk-free"` Phrasing in Fixed-Income / Sovereign Guides (Grade B)
- `ppf-rules-benefits-wealth-guide.html`, `ppf-vs-elss-vs-nps-india-2026.html`, `sukanya-samriddhi-yojana-ssy-guide.html`, `rbi-retail-direct-scheme-guide.html`, `treasury-bills-india-guide.html`, `lumpsum.html`, `fd-vs-mutual-funds-india.html`: Refer to PPF, SSY, G-Secs/T-Bills, or Bank FDs as `"risk-free"` without consistently distinguishing **sovereign/credit-default risk** from **inflation risk, liquidity/lock-in risk, and interest-rate (mark-to-market) risk** (or DICGC ₹5 lakh cap for bank FDs).

### 2.3 Missing Primary Official Source Links in HTML (10 Pages)
- **4 Core Pages with `research/*.md` but 0 primary official links in HTML:**
  - `8th-pay-commission-salary-calculator-fitment-factor.html`
  - `pmjjby-pmsby-jan-suraksha-scheme-guide.html`
  - `section-89-relief-form-10e-arrears-tax-guide.html`
  - `small-cap-mid-cap-large-cap-funds-india.html`
- **6 Category Hubs (`guides/*.html`):** `budgeting-and-salary.html`, `fd-and-fixed-income.html`, `gold-and-sgb.html`, `loans-and-emi.html`, `sip-and-mutual-funds.html`, `tax-planning.html`.

### 2.4 Generic Persona Boilerplate (AI/Template Fingerprint)
Multiple pages share an identical injected disclaimer (*"Illustrative example, not a real person: Names such as Rahul, Priya, Arun, Ananya, Vikram, Neha, Rohan, Suresh, Sneha, or Ramesh below refer to hypothetical calculation scenarios."*) paired with *"Meet Sneha..."* / *"Meet Rahul..."* storytelling. Replacing repeated fictional character intros with clean, transparent hypothetical rupee scenarios (*"Scenario A: ₹10,000/month SIP for 10 years"*) will eliminate template-style repetition.

### 2.5 Thin Category Hubs & Remaining Thin Articles (Grade C)
- `guides/gold-and-sgb.html` (201 words) and `guides/loans-and-emi.html` (261 words) are noticeably thinner than the other 4 hubs (578–1,135 words).
- 9 articles flagged by `tests/site_audit_suite.py` (`50-30-20-rule-india.html`, `direct-vs-regular-mutual-funds.html`, `fd-vs-mutual-funds-india.html`, `how-to-start-your-first-sip-step-by-step.html`, `inflation-impact-on-savings-india.html`, `mutual-fund-categories-guide.html`, `nifty-50-index-fund-guide-india.html`, `term-insurance-guide-india.html`, `what-happens-if-you-miss-sip-payment.html`) need deeper worked examples, sensitivity tables, and/or `research/*.md` documentation.
