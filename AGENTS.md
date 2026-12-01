# AGENTS.md — Calculatorship Workspace Agent Instructions

## Workspace Overview
- **Project:** Calculatorship ([https://www.calculatorship.in](https://www.calculatorship.in))
- **Mission:** High-accuracy, free Indian personal finance calculators and in-depth educational guides (SIP, tax regimes, loans, PPF, FD, EPF, NPS, etc.).
- **Author:** Tejas Waghmare, a student.
- **Audience:** Salaried employees, young professionals, first-time investors, and retail savers across India.
- **Core Priority:** Topics are personal finance and taxation. **Accuracy matters above all else.** Real people make money and tax decisions based on these guides.

---

## Mandatory Trigger: Article Writing & Publishing

Whenever the user says **"write an article about [topic]"**, or requests writing, drafting, creating, or updating an article or guide for Calculatorship:

**You MUST activate and follow the `write-article` skill step-by-step without exception.**
- **Skill Location:** [.agents/skills/write-article/SKILL.md](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/.agents/skills/write-article/SKILL.md) (also available at [skills/write-article/SKILL.md](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/skills/write-article/SKILL.md)).
- **Do not skip steps and do not shorten the process.**
- **Strict Stoppage Rule:** If a statutory rate or figure cannot be verified from a primary source, or web access is unavailable, STOP and report the gap. Do not guess or invent data.

---

## Core Non-Negotiable Rules

1. **Absolute Honesty & Zero Invention:**
   - Never invent facts, numbers, tax slabs, limits, dates, quotes, statistics, or case studies.
   - Never claim the author did something he did not do. Personal experiences come *only* from the author in the brief.
   - If not verifiable from an official source, it does not go into the article.
2. **Primary Sources Only:**
   - Every rate, rule, and deadline must come from official portals (Income Tax Dept, CBDT/Gazette, SEBI, AMFI, RBI, EPFO, India Post, NPS Trust, etc.).
   - Secondary news/blogs may provide context, but never be the sole source for a rule.
3. **Real Dates:**
   - Use the real date from the system clock for `"Published"` and `"Last reviewed"`. Never guess or backdate.
4. **Legislation & Tax Year Accuracy:**
   - Always state the applicable Financial Year (FY) / Assessment Year (AY).
   - Account for recent Finance Acts and the Income-tax Act 2025 (distinguishing section numbers from the 1961 Act where they differ).
5. **Code-Verified Calculations:**
   - Every calculation, table, and numerical worked example must be computed and verified by running Python or JavaScript calculator code. Never guess arithmetic.
6. **Writing Style & AI Fingerprint Removal:**
   - Plain, natural Indian English.
   - Follow [.agents/skills/humanizer/SKILL.md](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/.agents/skills/humanizer/SKILL.md): eliminate repetitive punchlines ("Habit beats luck"), filler intros, exaggerated significance, bolding overuse, and forced triplets.
7. **Technical & Template Compliance:**
   - Adhere strictly to [TEMPLATE_SPEC.md](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/TEMPLATE_SPEC.md) for HTML layout, metadata, CSS styling, and schema markup (Article, BreadcrumbList, visible FAQPage).
   - Ensure the page works 100% without JavaScript for article text.
   - Add new URLs to `sitemap.xml` with today's date as `lastmod`.
   - Add contextual inbound links from at least 3 existing related pages on the site to avoid orphan pages.

---

## Workflow Steps Summary
1. **Brief:** Confirm topic, audience, the single answer, and author's original input (log in `OWNER_TODO.md` if missing).
2. **Research:** Search primary sources, analyze gaps, write `research/[slug].md`, cross-check all numbers.
3. **Original Value:** Include at least 3 original-value elements (code-computed examples, comparison table, decision guide, common pitfalls, limitations, portal walkthrough, author input).
4. **Write:** Strict 10-part structure, direct answer in first 40–60 words, single disclaimer linking to `/disclaimer`.
5. **Verify:** Recalculate with code, check against `research/[slug].md`, verify links, avoid duplicate content, run Quality Checklist.
6. **Technical Setup:** Canonical, OpenGraph, JSON-LD, sitemap, 3+ incoming internal links.
7. **Report:** Deliver 5-point report (URL/file, sources, `REVIEW.md` flags, `OWNER_TODO.md` items, internal links/merges).
