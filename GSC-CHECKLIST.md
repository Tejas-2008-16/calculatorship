# Search Console & Indexing Checklist for Site Owner

This checklist provides step-by-step guidance for managing indexation and monitoring Google Search Console for **[Calculatorship.in](https://www.calculatorship.in)** following the SEO and trust overhaul.

---

## 1. Submit Updated Sitemap
1. Open [Google Search Console](https://search.google.com/search-console).
2. In the left navigation, select **Sitemaps** under *Indexing*.
3. If an old sitemap path was previously submitted (e.g. `sitemap_index.xml`), click on it and choose **Remove sitemap** from the top right menu.
4. In the **Add a new sitemap** input field, enter:
   ```text
   https://www.calculatorship.in/sitemap.xml
   ```
5. Click **Submit** and verify that the status reports **Success** with all 170 canonical URLs discovered.

---

## 2. Review "Why Pages Aren't Indexed"
In Search Console, navigate to **Pages** under *Indexing*. Inspect the breakdown table and address any flagged status:

- **"Crawled - currently not indexed":**
  - **Reason:** Google evaluated the page but previously determined the depth, uniqueness, or internal linking wasn't sufficient for immediate indexation.
  - **Overhaul fix:** All orphan pages have now been fully linked from `/blog` and given standardized meta tags, unique introductory answers, worked examples, FAQs, and dual educational disclaimers.
  - **Action:** Request indexing for your top 5–10 priority guide URLs first.
- **"Discovered - currently not indexed":**
  - **Reason:** Google found the URL (via sitemap or link) but has not yet allocated crawl budget to fetch it.
  - **Overhaul fix:** Orphan pages are now reachable within 3 clicks from the homepage through `/blog`, and near-duplicate thin URLs have been 301-redirected.
  - **Action:** As Google recrawls `sitemap.xml` and `/blog`, these will transition naturally into the crawl queue.
- **"Duplicate, Google chose different canonical":**
  - **Reason:** Conflicting trailing slashes or `.html` extensions.
  - **Overhaul fix:** Clean URLs without `.html` are now enforced consistently across `<link rel="canonical">`, `sitemap.xml`, internal links, and server redirect rules in `vercel.json` and `_redirects`.
- **"Page with redirect":**
  - **Overhaul fix:** The 9 duplicate/legacy files have been pruned and mapped via 301 permanent redirects in `vercel.json`. Google will transfer equity to the primary canonical targets.

---

## 3. High-Priority URL Inspection & Indexing Requests
Google imposes a daily quota on manual indexing requests. Request indexing on these priority URLs first (submit 3 to 5 per day to avoid quota exhaustion):
- `https://www.calculatorship.in/` (Homepage & SIP Calculator)
- `https://www.calculatorship.in/blog` (Central Guides Hub)
- `https://www.calculatorship.in/about` (Author credentials & transparency)
- `https://www.calculatorship.in/contact` (Feedback form)
- `https://www.calculatorship.in/income-tax-calculator`
- `https://www.calculatorship.in/ppf-calculator`
- `https://www.calculatorship.in/emi-calculator`
- `https://www.calculatorship.in/80c-deductions-guide`
- `https://www.calculatorship.in/capital-gains-tax-india`
- `https://www.calculatorship.in/old-vs-new-tax-regime`

---

## 4. Ongoing Monitoring (Weeks 1 to 6)
- Indexation status is governed autonomously by Google's crawl pipeline and typically takes 3 to 6 weeks to reflect full site changes.
- Check **Pages** report once a week to watch the green "Indexed" count rise as previously unindexed URLs get processed.
- Avoid publishing multiple thin variations of the same topic. Focus on publishing fewer, deeper guides with step-by-step mathematical breakdowns.
