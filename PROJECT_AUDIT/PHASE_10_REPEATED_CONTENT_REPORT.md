# PHASE 10 — REPEATED CONTENT & SCRIPT AUDIT REPORT

**Audit Date:** 2026-11-29  

---

## 1. Content-Generation & Bulk-Edit Scripts Inspected
- **`enrich_articles_content.py` (485 lines):** Previously injected a shared `common_regulatory_notice` (`"Indian Regulatory Oversight & Investor Grievance Architecture"`). **Verification:** `0` HTML pages currently contain `"Indian Regulatory Oversight"`, confirming later `research-rewrite` batches and manual edits replaced that template block.
- **`scripts/generate_new_articles.py`, `scripts/write_article_2.py`, `scripts/write_article_3.py`:** Batch generators used during earlier `research-rewrite` sprints, paired with `research/*.md` (139 files).

---

## 2. Repeated Paragraphs Across All 155 HTML Pages (`>= 60` chars, `>= 3` pages)

Automated scan found **25** repeated `<p>` blocks (`>= 3` pages). All of them fall into structural/boilerplate categories rather than duplicated core educational explanations:

| Occurrences | Repeated Block Type & Opening Text | Remediation Needed? |
|---:|---|---|
| **39x** | Standard educational disclaimer: *"General educational information only. Not a SEBI-registered investment advisor..."* | Acceptable (standard disclaimer) |
| **30x** | Hypothetical persona boilerplate: *"Illustrative example, not a real person: Names such as Rahul, Priya, Arun, Ananya, Vikram, Neha, Rohan, Suresh, Sneha, or Ramesh..."* | **Yes** — Replace repeated named characters with clean rupee scenarios |
| **29x** | Sources intro boilerplate: *"Sources & References All figures and regulatory details in this article are sourced from..."* | Minor (template header) |
| **29x** | Review date boilerplate: *"Last reviewed: September 2026. Content is updated when regulatory changes occur."* | Should match actual per-page verification dates |
| **4x–10x** | Author bio card variants (`10x`, `9x`, `9x`, `6x`, `5x`, `5x`, `5x`, `4x`, `4x`) | Acceptable (author attribution) |

**Conclusion:** Article body paragraphs are largely distinct across topics, but the **30x persona-name boilerplate** and **29x generic source/date intros** create a noticeable template fingerprint.
