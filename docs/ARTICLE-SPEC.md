# Calculatorship Article Specification (`docs/ARTICLE-SPEC.md`)

Every educational guide and article on Calculatorship must meet every rule below before publication.

---

## 1. Search Intent & Outline
- Start from the **real search intent** of the page's primary keyword and build the outline from that intent.
- **Do NOT reuse the same headings across articles.** Never use a fixed template of sections.
- **Direct Answer:** The first 2 to 3 sentences (within the first 80 words of `<article>`) must answer the main question directly.
- **Length:** 900 to 1,800 useful words depending on intent; zero padding or filler.

---

## 2. Mandatory Original Value
Each article must include:
1. **Worked rupee examples** computed by our own calculator code, with the script and outputs stored in `data/examples/<slug>.json`.
2. **At least one comparison table or explicit decision rule** ("choose X if..., choose Y if...").
3. **Common mistakes** with their concrete rupee impact.
4. **Exact steps** naming the official portal or form (only if verified).
5. **India-specific edge cases** (senior citizens, NRIs, joint holders, minors, etc.) where relevant.
6. **Short "What changed in 2026" note** when a statutory rule actually changed (Income-tax Act, 2025, Budget 2026), **only if verified**.

---

## 3. Primary Sources & Accuracy
- Every rate, limit, date, and statutory rule must cite a **primary source** (`incometax.gov.in`, `incometaxindia.gov.in`, `sebi.gov.in`, `rbi.org.in`, `amfiindia.com`, `indiapost.gov.in`, `npscra.nsdl.co.in`, `epfindia.gov.in`, `nsdl.co.in`, `cdslindia.com`).
- **Minimum 3 official sources per guide**, each returning HTTP `200`.
- **Zero guessing:** If a rate, section mapping, or rule cannot be verified, leave it out and log `(page, claim, why unsure)` in `docs/verify-list.md`.
- **Tax Pages:** Use **"Tax Year"** terminology and **Income-tax Act, 2025** section numbers with the old 1961 Act number in brackets (e.g., `Section 123 (Section 80C of the 1961 Act)`), taken strictly from the official mapping.
- **Rates:** Read statutory rates from `data/rates.js` (or `data/rates.json`) with `validUntil`.

---

## 4. Honesty & Author Experience
- Never invent people, testimonials, anecdotes, quotes, credentials, or statistics. **No fictional characters** (no "Rohan", "Priya", "Amit", "Illustrative example, not a real person").
- Real experience comes only from the author:
  - `docs/author-input-questions.md` holds 3 targeted questions per article.
  - When `docs/author-input-answers.md` exists, weave those answers in as first-person `"From my experience"` paragraphs, exactly as given.

---

## 5. Writing Style & Banned Phrases
- Plain, specific, concrete Indian English; vary sentence length.
- **Banned AI-sounding phrases:**
  - `"in today's fast-paced world"`
  - `"navigating the"`
  - `"delve"`
  - `"landscape"`
  - `"unlock"`
  - `"game-changer"`
  - `"it's important to note"`
  - `"in conclusion"`
  - `"comprehensive guide"`
  - `"whether you're a beginner or"`
  - `"ultimate guide"`
  - `"journey"`
- Avoid forced triplets, stacked rhetorical questions, and repeated `"Key takeaways"` boxes.

---

## 6. Required Page Elements & Technical Markup
- **1 hero image** (WebP `480`/`768`/`1200` with `srcset`, `width`/`height` set, meaningful `alt`, eager loading; all other images `loading="lazy"`; total image weight `< 250 KB` per page).
- **1 to 3 inline SVG diagrams or charts** generated via `tools/diagrams.py` with `<figcaption>` stating the takeaway, accessible `<title>` and `<desc>`, and readable at `360px`.
- **Sources list** (3+ primary portals returning `200`).
- **Last updated** date (changed only when content actually changes).
- **3 to 5 contextual internal links:** related calculator in the first third of the article, plus related guides.
- **Breadcrumbs** (`<nav aria-label="Breadcrumbs">`).
- **JSON-LD:** `Article` + `BreadcrumbList` (plus `FAQPage` only if real, visible FAQs are on the page).
- **One short disclaimer line** under the byline (`Educational information, not personalised advice.`); full disclaimer lives only on `/disclaimer`.
- **No inline `style=""` attributes** on content elements; use semantic classes from `/css/style.css`.
- **SEO metadata:** `<title>` under 60 characters; `<meta name="description">` 140–155 characters; exactly one `<h1>`.
- **Zero duplicate text:** no run of 12+ identical words shared with any other page; no page sharing over 15% of sentences with another page.
