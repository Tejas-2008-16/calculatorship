# Calculatorship.in Discovery Report (Phase 0)

**Date of Audit**: October 2026  
**Auditor**: Antigravity Technical SEO & Engineering Subsystem  
**Site URL**: `https://www.calculatorship.in`  
**Corpus / Repo**: `Tejas-2008-16/calculatorship`  

---

## 1. Hosting, Platform & Build System

| Property | Current Status | Notes |
| :--- | :--- | :--- |
| **Hosting Platform** | Vercel (`vercel.json` present) + Netlify-compatible (`_redirects` present) | `vercel.json` configures `cleanUrls: true`, cache headers for static assets, and custom 301 redirects. |
| **Build System** | Static HTML with standalone Python helper scripts (`scripts/`). No formal Node/bundler framework. | Plain static HTML files served directly. |
| **Page Generation** | Manual HTML files + automated Python batch enhancement scripts (`scripts/execute_overhaul.py`, `scripts/batch_overhaul.py`). |
| **Shared Header/Footer/CSS** | Inlined inside each individual HTML file. Shared styles loaded from `style.css` (v2.2, 52 KB). |
| **Sitemap & Robots** | `sitemap.xml` generated via `scripts/update_sitemap_xml.py` / `scripts/rebuild_sitemap.py`. `robots.txt` static file at root. |

---

## 2. Inventory Breakdown

- **Total HTML Files in Repository**: 172 files
- **Financial Calculators** (10 existing):
  - `index.html` (currently serves as the SIP Calculator)
  - `lumpsum.html` (Lumpsum Investment Calculator)
  - `step-up.html` (Step-Up SIP Calculator)
  - `goal.html` (Target Goal Planner)
  - `ppf-calculator.html` (Public Provident Fund Calculator)
  - `swp-calculator.html` (Systematic Withdrawal Plan Calculator)
  - `emi-calculator.html` (Loan EMI & Prepayment Calculator)
  - `fd-calculator.html` (Fixed Deposit Calculator)
  - `budget-planner.html` (50/30/20 Budget Planner)
  - `income-tax-calculator.html` (Old vs New Regime Income Tax Calculator)
- **Legal & Policy Pages** (4 files):
  - `disclaimer.html`
  - `terms.html`
  - `privacy.html`
  - `cookies.html`
- **Utility / Hub Pages** (5 files):
  - `about.html`
  - `contact.html`
  - `blog.html` (Blog & Guides Hub - listing 109 guides previously, while 152 guide files exist)
  - `sitemap.html` (HTML Sitemap)
  - `404.html` (Custom Not Found Page)
- **Guide / Educational Article Files**: 152 files (plus 1 duplicate/legacy file).
  - *Discrepancy Note*: The homepage and blog previously marketed "109 guides", but `scripts/inventory.py` and `ARTICLE_INVENTORY.md` document exactly 152 active article files. 43 guides were previously unlinked or under-represented in the main blog cards grid.

---

## 3. Existing SEO, URL & Architecture Problems Identified

1. **Homepage Title Truncation**:
   - Current Title: `SIP Calculator — Calculate Monthly Mutua... | Calculatorship`
   - Issue: Ellipsis was hardcoded into `<title>`, truncating search snippet visibility.
2. **URL Canonical & Extension Inconsistencies**:
   - Navigation links use extensionless paths (`/lumpsum`, `/step-up`, `/ppf-calculator`).
   - Many body links and older internal links reference `.html` (`/lumpsum.html`, `/step-up.html`).
   - `vercel.json` has `cleanUrls: true`, which automatically strips `.html` on Vercel, but Search Console historically indexed `.html` URLs, causing dual URL signals and potential redirect hops.
3. **Homepage Role Conflict**:
   - The root `/` (`index.html`) is currently titled and structured solely as the "SIP Calculator".
   - There is no central directory hub on the homepage grouping all 10+ calculators (Investing, Loans, Tax, Retirement, Salary).
4. **AdSense & Monetization Rules**:
   - AdSense scripts are included, but need strict slot management with min-height containers to prevent CLS, and must be suppressed on thin/utility pages (`404.html`, `contact.html`, legal pages).
5. **Tax Act Transition (Income-tax Act, 2025 vs 1961)**:
   - Several guides reference Sections 80C, 80D, 10(10), 54F, 89 under the 1961 Act without clear disclaimers regarding the Income-tax Act, 2025 transition applicable for tax years starting 1 April 2026.

---

## 4. Design Tokens & Brand Assets Kept

All existing brand tokens will be preserved to maintain brand identity:
- **Primary Emerald**: `#00A87D` (dark: `#007A50`, soft: `#E6F8F3`, border: `#A7F3D0`)
- **Theme Color & Background**: `#F3F7F5` (elevated: `#F8FAFC`, hover: `#F1F5F9`, card: `#FFFFFF`)
- **Typography Palette**:
  - Primary text: `#0F172A` (Slate 900)
  - Secondary text: `#334155` (Slate 700)
  - Muted text: `#475569` (Slate 600)
- **Brand Assets**:
  - `logo-light.svg` (Header brand logo)
  - `logo-dark.svg`
  - `logo-footer.svg`
  - `favicon.svg` & `favicon.ico`
  - `og-image.webp` & `og-image.png` (Fallback social graph cards)

---

## 5. Next Steps
Proceeding to **Phase 1: Shared Site Infrastructure** (establishing shared head partial, header, footer, rates data store, `ads.txt`, GA4 config, and verification standards).
