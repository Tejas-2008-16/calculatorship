# Weekly Search Console SEO Checklist (`docs/seo-weekly-checklist.md`)

Check Google Search Console every Monday (last 28 days vs previous 28 days) and take the matching action below.

| Metric to Check | What to Look For | Action to Take |
|---|---|---|
| **Total Impressions** | Rising or falling trend across India (`country: IND`) | If falling on a core cluster, check Indexing > Pages for newly dropped URLs or crawl errors. |
| **Total Clicks & CTR** | Pages with > 100 impressions and CTR < 1.0% | Rewrite `<title>` (< 60 chars) to match the top query phrasing + exact number/benefit; tighten `<meta description>` to 140–155 chars. |
| **Average Position** | Queries sitting at positions 6–20 ("striking distance") | Add 2–3 contextual internal links from related calculators/guides using descriptive anchor text; expand missing sub-questions in the page body. |
| **Indexed Pages** | Sudden drop below ~92 live pages or spike in "Excluded" | Inspect Coverage reasons (`Page with redirect`, `404`, `Duplicate`). Confirm `sitemap.xml` only lists live 200-status canonicals and run `python tools/check-links.py`. |
| **Top Queries** | New Indian finance queries gaining impressions without a dedicated section | If the query fits an existing guide/calculator, add a dedicated H2 + worked rupee example; if it needs a new tool, log it in `docs/AUTHOR-TODO.md`. |
| **Core Web Vitals / Mobile** | Any URL flagged for LCP > 2.5s or CLS > 0.1 | Check image `width`/`height`, inline critical CSS, and ensure no blocking third-party scripts were introduced. |
