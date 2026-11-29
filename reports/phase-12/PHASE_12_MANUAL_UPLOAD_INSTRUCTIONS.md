# Phase 12 Manual Upload Instructions

**Package Folder:** [MANUAL_UPLOAD_READY/](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/MANUAL_UPLOAD_READY)  
**Manifest:** [PHASE_12_MANUAL_UPLOAD_MANIFEST.csv](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/reports/phase-12/PHASE_12_MANUAL_UPLOAD_MANIFEST.csv)

## Steps for the Site Owner
1. **Upload the contents of `MANUAL_UPLOAD_READY/`** (`193` production files, including all HTML pages, `style.css`, `theme.js`, `vercel.json`, `sitemap.xml`, `robots.txt`, `fonts/`, `diagrams/`, and `guides/`) to your hosting root / GitHub repository branch connected to Vercel.
2. **Do not upload** `reports/`, `research/`, `tests/`, `PROJECT_AUDIT/`, `.agents/`, or `skills/`.
3. **Post-Deployment Verification:**
   - Verify `https://www.calculatorship.in/dividend-income-tax-india-guide` shows the updated `₹10,000` TDS threshold.
   - Verify `https://www.calculatorship.in/fonts/inter.woff2` and `https://www.calculatorship.in/guides/sip-and-mutual-funds` return `HTTP 200` (fixing the `404`s observed on the older live build).
   - Verify `https://www.calculatorship.in/lumpsum.html` returns `301` → `/lumpsum`.
4. **Google Search Console:** After verifying live `HTTP 200`, submit `https://www.calculatorship.in/sitemap.xml` and request re-indexing for `/dividend-income-tax-india-guide`, `/nifty-50-index-fund-guide-india`, and `/sovereign-gold-bond-sgb-guide-india`.
