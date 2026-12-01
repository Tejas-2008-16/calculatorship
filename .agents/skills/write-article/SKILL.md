---
name: write-article
description: Mandatory, step-by-step workflow for researching, writing, calculating, verifying, and publishing high-accuracy financial articles and guides for Calculatorship (https://www.calculatorship.in). Enforces non-negotiable honesty rules, verified primary sources, code-computed examples, template compliance, and structured quality audits.
---

# Write Article Skill — Calculatorship

This skill defines the mandatory, non-negotiable process for researching, writing, calculating, verifying, and publishing articles on **calculatorship.in**. 

Whenever the user says **"write an article about [topic]"** (or requests creating, writing, or drafting any article or guide for the site), **you must follow this skill exactly, step by step. Do not skip steps and do not shorten the process.**

---

## Site Context

- **Site:** [https://www.calculatorship.in](https://www.calculatorship.in)
- **Mission:** Free Indian financial calculators and educational personal finance guides (SIP, income tax, loans, PPF, FD, EPF, NPS, etc.).
- **Author:** Tejas Waghmare, a student.
- **Audience:** Salaried employees, young professionals, first-time investors, and retail savers across India.
- **Core Principle:** Topics are personal finance, taxation, and law. **Accuracy matters more than anything else.** Readers make real-world financial and tax decisions based on these pages. Errors cause financial harm or legal penalties.

---

## Non-Negotiable Honesty Rules

1. **Never invent anything:** No facts, figures, tax rules, slabs, exemption limits, rates, dates, quotes, statistics, case studies, testimonials, personal stories, or credentials. If a detail could not be verified from a source, it **does not go in the article**.
2. **Never claim the author did something he did not do:** No "I tested", "I invested", "I opened", "from my room in Pune", or personal anecdotes unless explicitly provided by the author in the brief. Personal experience comes **only** from the author in the brief.
3. **Every number, rate, limit, deadline, and legal reference must come from an official or primary source:**
   - *Primary sources:* Income Tax Department (`incometaxindia.gov.in`), CBDT circulars/Gazette notifications, statutory text of the Income-tax Act, SEBI, AMFI, Reserve Bank of India (RBI), official portals (NSDL, UIDAI, EPFO, NPS Trust/PFRDA, India Post, Ministry of Finance, etc.).
   - *Secondary sources:* Reputable news portals, CA portals, and blogs can only support context or initial orientation, **never** serve as the sole source for a rule, limit, or rate.
4. **Use today's real date, taken from the system clock:** Never guess the date.
   - `"Published"` is today's real date.
   - `"Last reviewed"` is the date the research was actually conducted.
   - Never backdate, and never modify `"last reviewed"` unless the research was truly re-verified.
5. **Stop if unverified:** If web search/access is unavailable or a fact cannot be verified from a primary source, **STOP and notify the author what is missing**. Do not fill gaps from memory or training data assumptions. Mark unverifiable items clearly as `[NEEDS VERIFICATION]` in `REVIEW.md`, and do not publish the article until resolved.
6. **Track tax and finance law changes:** Always check whether a rule applies to the current financial year (FY) / Assessment Year (AY), and whether it was amended by the latest Union Budget, Finance Act, CBDT notification, or the **Income-tax Act 2025** (which replaces the 1961 Act from April 2026, where section numbers may differ; explicitly state both section numberings where they differ). Always explicitly state the Financial Year / Tax Year each rule applies to.
7. **Keep the AI-assistance notice truthful:** If the article was drafted with AI assistance, the notice stays until a human (the author) has reviewed and edited it. Never hide it or fake sole human authorship.

---

## Step-by-Step Workflow

```
[Step 1: Brief] ➔ [Step 2: Research & research/[slug].md] ➔ [Step 3: Original Value] ➔ [Step 4: Write Draft] ➔ [Step 5: Verify & Audit] ➔ [Step 6: Technical Setup] ➔ [Final Report]
```

---

### STEP 1: BRIEF (Ask only if missing)

Confirm the core parameters before starting:
1. **Topic:** Specific financial concept, product, or tax rule.
2. **Target Reader:** E.g., salaried IT professional choosing tax regimes, beginner starting SIPs, retiree parking lumpsum.
3. **The One Question:** The single primary question the article must answer for the reader within the first two paragraphs.
4. **Original Input from Author:** Any personal examples, screenshots, opinions, real experiences, or specific numbers calculated by the author.
   - *If none provided:* Explicitly state so, proceed with objective analysis, and log the needed owner additions in `OWNER_TODO.md`. **Do not fake personal experience.**

---

### STEP 2: RESEARCH (Before writing a single paragraph)

1. **Search & Read Primary Sources:**
   - Execute web searches using primary domain operators (`incometaxindia.gov.in`, `rbi.org.in`, `sebi.gov.in`, `amfiindia.com`, `epfindia.gov.in`, `indiapost.gov.in`, etc.).
   - Read the actual page content and statutory circulars, not just search snippets or headlines.
2. **Competitive Gap Analysis:**
   - Inspect what top pages currently rank for the query.
   - Identify their deficiencies: outdated tax slabs, missing edge cases, generic advice without math, lack of realistic worked examples, or ignored recent amendments.
3. **Create `/research/[slug].md`:**
   Before drafting, create a research log document in `research/[slug].md` containing:
   - Topic, slug, date researched, target keyword.
   - Reader questions identified.
   - **Sources list:** Title, publisher, URL, date accessed, date published/updated.
   - **Exact facts extracted:** Paraphrased accurately with corresponding source attribution and which article section uses each fact.
   - **Source conflicts:** Any discrepancies between sources and how they were legally/factually resolved.
4. **Cross-Check Requirement:**
   - Every important figure, limit, tax slab, penalty, or deadline must be cross-checked across at least **2 independent sources**, or **1 verified primary official source** with its publication/effective date.

---

### STEP 3: ORIGINAL VALUE (What sets this guide apart)

Every article must contain **at least 3** of the following 7 high-value elements, built from real data or real calculation:

1. **Worked Calculation Produced by Calculator Code:**
   - Run Python/JavaScript calculation scripts or the site's own calculator logic.
   - Clearly state: Inputs (principal, tenure, rate, slab), exact formula used, intermediate breakdown, and final result.
   - Never approximate arithmetic by manual guessing.
2. **Comparison Table Built from Verified Numbers:**
   - E.g., side-by-side comparison of taxation, lock-in, expected risk/return, and liquidity across instruments.
3. **Decision Guide:**
   - Concrete logic rules: *"If you are [Condition A], choose [Option X] because [Reason 1]; if you are [Condition B], choose [Option Y] because [Reason 2]."*
4. **Common Mistakes & Pitfalls Section:**
   - Based on real statutory rules, defective return notices under Section 139(9), interest penalties (Section 234A/B/C), or common investor missteps.
5. **Assumptions and Limitations Section:**
   - Clearly labeled caveats: tax slab assumptions, surcharge/cess inclusion, inflation adjustments, and non-guaranteed market returns.
6. **Step-by-Step Practical Portal Process:**
   - Actionable instructions matching the current UI of official portals (e-Filing portal, EPFO Member portal, RBI Retail Direct, or AMC/CAMS/KFintech).
7. **Author's Own Input:**
   - Direct real-world context, calculations, or perspectives supplied by the author in the brief.

**Word Count & Density:**
- Target: **1,200 to 2,500 words** depending on topic depth.
- No fluff or padding. A concise, accurate, actionable 1,400-word guide is vastly superior to a bloated 3,000-word generic article.

---

### STEP 4: WRITE

#### Structure (Follow in exact order)

1. **H1 Heading:** Exactly one H1 containing the primary topic and keyword naturally.
2. **Direct Answer (First 2 Paragraphs):** 
   - 40 to 60 words that directly and unambiguously answer the reader's core question immediately.
   - Follow with a short disclaimer pill/note under H1 linking to `/disclaimer`.
3. **Key Takeaways Box:** 3 to 5 clear, bulleted summary points.
4. **Body Sections (H2 & H3):**
   - Headings structured around real user questions and logical progression.
   - Formatted tables with proper headers (`<th>`) and responsive wrapping.
   - Numbered steps for sequential actions.
5. **Worked Examples:** Clear scenario tables or code-calculated results.
6. **Common Mistakes to Avoid:** Realistic missteps with exact corrective actions.
7. **Visible FAQ Section:**
   - 4 to 6 real, non-trivial reader questions answered fully in visible text.
8. **Sources List:**
   - Listed at the bottom with outbound links to the official primary documents/portals and the date accessed.
9. **Author Byline & Metadata Block:**
   - Author: Tejas Waghmare (linking to `/author`).
   - "Published" date (today's real date) and "Last reviewed" date.
   - Explicit declaration of the Financial Year / Assessment Year the rules apply to.
10. **Related Internal Links:**
    - Contextual links to 3 to 5 related guides on `calculatorship.in` plus a direct callout card linking to the relevant interactive calculator on the site.

#### Editorial & Style Rules

- **Language:** Plain, natural, clear English tailored for an Indian audience. Mix short and longer rhythmic sentences.
- **Humanizer Enforcement:** Strictly eliminate AI writing patterns (see `.agents/skills/humanizer/SKILL.md`):
  - No repeated two-word punchlines ("Habit beats luck", "Consistency is key", "Start early").
  - No generic filler intros ("In today's fast-paced world", "Navigating the labyrinth of taxes", "In the dynamic landscape").
  - No marketing hype, no guaranteed-return promises, no unsubstantiated "best" claims.
  - No excessive em-dashes, no boldface overuse, no robotic synonym cycling.
- **Jargon:** Define every financial or tax acronym (ELSS, LTCG, STCG, AIS, TIS, NAV, VPF, XIRR) the first time it is introduced.
- **Compliance & Disclaimer:**
  - This is financial education, not individual investment, tax, or legal advice.
  - Explain mechanisms and statutory frameworks. Explicitly advise consulting a Chartered Accountant (CA) or SEBI-registered Investment Adviser (RIA) for personal decisions.
  - Use exactly **one** clean disclaimer notice under the H1 linking to `/disclaimer`. Avoid repeating heavy disclaimer blocks throughout the content.
- **Code & HTML Integrity:** Adhere strictly to `TEMPLATE_SPEC.md` for semantic markup, typography, colors, CSS classes, and container layout.

---

### STEP 5: VERIFY

Before finalizing the page, run this strict audit pass:

1. **Number Matching:** Re-verify every single figure, interest rate, tax threshold, limit, and calculation in the draft against `research/[slug].md`.
2. **Code Re-Calculation:** Re-run calculation scripts for all worked examples. Verify that principal, rate, tenure, and compound interest / tax arithmetic match to the last rupee.
3. **Link Health:** Confirm all citations point to valid official URLs.
4. **Cannibalization & Deduplication Check:**
   - Search existing site inventory (`ARTICLE_INVENTORY.md` or workspace HTML files).
   - Verify the article does not duplicate an existing page.
   - If an existing article overlaps heavily, propose updating or consolidating the existing page instead of creating a competing URL.
5. **Quality Checklist Audit:** Evaluate all 11 criteria in the Quality Checklist. If any fails, the draft must be revised before proceeding.

---

### STEP 6: TECHNICAL & PAGE SETUP

1. **Metadata Standards:**
   - `<title>`: 50–60 characters, ending with ` | Calculatorship`.
   - `<meta name="description">`: 150–160 characters summarizing key takeaway, formula, and tax year.
   - Canonical URL: Self-referencing `https://www.calculatorship.in/[article-slug].html`.
   - Open Graph (`og:title`, `og:description`, `og:url`, `og:type="article"`, `og:image="https://calculatorship.in/og-image.webp"`) and Twitter Card tags.
   - Document tag: `<html lang="en-IN">`.
2. **Structured Data (JSON-LD):**
   - `Article`: with `author` (Tejas Waghmare), `publisher` (Calculatorship), `datePublished`, and `dateModified` using real ISO-8601 dates.
   - `BreadcrumbList`: Home > Topic Hub > Article.
   - `FAQPage`: Schema must **strictly match** the visible FAQ text on the page (no hidden schema-only questions).
3. **No-JS Accessibility:**
   - The full text, tables, and examples must exist in the clean HTML response on initial load. JavaScript should only enhance themes and interactive calculators.
4. **Internal Linking & Sitemap Integration:**
   - Add the new page URL to `sitemap.xml` with today's date as `<lastmod>`.
   - Update at least **3 existing related articles** on the site to add natural contextual backlinks pointing to the new article (ensuring no orphan pages).

---

## Quality Checklist (All 11 Must Pass)

Every article must clear all 11 checks:

- [ ] **1. Primary Sources:** Every statutory rule, figure, and rate has an official primary source logged in `research/[slug].md`.
- [ ] **2. Real Dates & Tax Year:** System clock used for publish/review dates; financial year (e.g., FY 2024-25 / FY 2025-26 / Income-tax Act 2025) explicitly stated.
- [ ] **3. Code-Verified Math:** All worked examples and tables were generated or verified by running calculation code.
- [ ] **4. Three Original-Value Elements:** Contains at least 3 of the 7 original value features (worked code calculation, custom comparison table, decision matrix, common pitfalls, explicit limitations, official portal guide, or verified author input).
- [ ] **5. Immediate Answer:** Directly answers the core reader query in the first 40–60 words (within the first two paragraphs).
- [ ] **6. Strict Honesty:** No invented experiences, quotes, statistics, author actions, or fake credentials.
- [ ] **7. Human Tone:** Free of AI filler, repetitive punchlines, hyperbolic adjectives, and fake confidence.
- [ ] **8. No Content Cannibalization:** Confirmed unique topic and keyword intent against existing site inventory.
- [ ] **9. Visible Sources List:** Primary official sources linked at the foot of the article with access dates.
- [ ] **10. Technical & Schema Compliance:** Title, meta description, Open Graph, BreadcrumbList, Article, and visible-only FAQPage schemas validated.
- [ ] **11. Issues Resolved or Flagged:** Any open questions recorded in `REVIEW.md` and owner action items recorded in `OWNER_TODO.md`.

---

## Output Report After Every Article

Whenever an article is drafted or updated, provide this concise final summary report to the user:

1. **Article URL / File:** Path to the generated or updated HTML file (e.g., `[slug].html`).
2. **Sources Used:** Bulleted list of primary sources with exact official URLs and dates accessed.
3. **REVIEW.md Flags:** Any items that could not be 100% verified or need the author's editorial decision.
4. **OWNER_TODO.md Actions:** Recommended original author inputs (personal experience, screenshots, custom perspectives) that would make the guide even stronger.
5. **Internal Links & Consolidation:** Existing pages updated with incoming links to this new article, plus any pages that should be merged or redirected.

---

> [!IMPORTANT]
> **Stoppage Rule:** If at any point web access is down, a critical tax rate cannot be verified from an official government or regulatory portal, or a calculation cannot be confirmed via code, **STOP immediately**. Explain the exact gap to the author and ask for direction rather than guessing or continuing.
