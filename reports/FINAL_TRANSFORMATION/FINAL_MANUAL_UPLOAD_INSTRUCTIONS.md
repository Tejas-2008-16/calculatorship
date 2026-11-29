# Final Manual Upload Instructions

**Package Folder:** [MANUAL_UPLOAD_READY/](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/MANUAL_UPLOAD_READY) (`189` files)  
**Manifest:** [FINAL_MANUAL_UPLOAD_MANIFEST.csv](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/reports/FINAL_TRANSFORMATION/FINAL_MANUAL_UPLOAD_MANIFEST.csv)

## Deployment Steps for the Site Owner
1. Complete owner sign-off on [OWNER_ACTION_REQUIRED.md](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/reports/FINAL_TRANSFORMATION/OWNER_ACTION_REQUIRED.md).
2. Upload the complete contents of `MANUAL_UPLOAD_READY/` to your Vercel-connected repository or deployment root (do **not** upload `reports/`, `research/`, `tests/`, `PROJECT_AUDIT/`, `audit/`, or `advertising-backup/`).
   - *(Note: If deploying to Netlify or Cloudflare Pages instead of Vercel, also include `_redirects` from the repository root.)*
3. After deployment, verify `HTTP 200` on:
   - `https://www.calculatorship.in/fonts/inter.woff2`
   - `https://www.calculatorship.in/guides/sip-and-mutual-funds`
   - `https://www.calculatorship.in/dividend-income-tax-india-guide` (confirm `₹10,000` TDS threshold)
   - `https://www.calculatorship.in/ads.txt`
4. Verify `HTTP 301` on `https://www.calculatorship.in/lumpsum.html` → `/lumpsum`.
5. Submit `https://www.calculatorship.in/sitemap.xml` in Google Search Console and request re-indexing for updated guides.
