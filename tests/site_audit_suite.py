"""
Calculatorship Comprehensive Site Audit Suite
Tests ALL HTML pages and site configuration files for:
  1. AdSense Compliance (exact script, meta tag, ads.txt, robots.txt Mediapartners-Google, Low Value Content risk)
  2. Google Search Console & GA4 Integrity (untouched verification meta & gtag G-0C93Q0VBQP)
  3. Technical SEO, AEO & GEO (title, unique meta description, canonical, H1, schema JSON-LD, sitemap.xml, llms.txt)
  4. Humanizer / Anti-AI-Slop Quality (24 patterns: AI buzzwords, em-dash overuse, emojis, smart quotes, filler phrases, copula avoidance, negative parallelisms, boilerplate)
  5. Editorial Depth & Readability (word count, worked examples, tables, FAQs, disclaimers, author attribution)
"""

import glob
import json
import os
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from datetime import datetime

EXPECTED_ADSENSE_CLIENT = "ca-pub-7598871729388798"
EXPECTED_ADS_TXT = "google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0"
EXPECTED_GSC_TOKEN = "wI-yq01MPBD-S1JZtupXa2CAdSvWceD5Kv0FvPJFDM8"
EXPECTED_GA4_ID = "G-0C93Q0VBQP"

# 24 Humanizer AI-Slop Patterns
AI_BUZZWORDS = [
    r"\bdelve\b", r"\bdelving\b", r"\bdelves\b",
    r"\btapestry\b", r"\btapestries\b",
    r"\btestament\b",
    r"\blandscape\b",
    r"\bpivotal\b",
    r"\bunderscore\b", r"\bunderscores\b", r"\bunderscoring\b",
    r"\bshowcasing\b", r"\bshowcase\b",
    r"\badditionally\b",
    r"\bvibrant\b", r"\bbreathtaking\b", r"\bnestled within\b",
    r"\bserves as\b", r"\bboasts\b",
    r"\bunlock the\b", r"\bunleash\b", r"\bembark on\b", r"\bnavigate the complexities\b",
    r"\bin today's fast-paced\b", r"\bin the ever-evolving\b", r"\bgame-changer\b",
    r"\bcomprehensive guide\b", r"\bseamless\b", r"\bseamlessly\b", r"\bholistic\b",
    r"\bleverage\b", r"\bsynergy\b", r"\bparamount\b", r"\bmyriad\b", r"\bplethora\b",
    r"\bfoster\b", r"\bcatalyst\b", r"\brealm\b", r"\bcornerstone\b",
]

FILLER_PATTERNS = [
    r"\bin order to\b",
    r"\bdue to the fact that\b",
    r"\bit is important to note that\b",
    r"\bit is worth noting that\b",
    r"\bneedless to say\b",
    r"\bit's not just\b", r"\bit is not just\b", r"\bnot just [^.,;]+, it's\b",
    r"\bdespite challenges\b",
    r"\bthe future looks bright\b",
    r"\bi hope this helps\b",
    r"\bas an ai\b",
    r"\bgreat question\b",
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\U00002600-\U000027BF"
    "]+",
    flags=re.UNICODE,
)

SMART_QUOTES_RE = re.compile(r"[\u2018\u2019\u201C\u201D]")

UTILITY_PAGES = {
    "404.html", "about.html", "author.html", "blog.html", "calculators.html",
    "contact.html", "cookies.html", "corrections.html", "disclaimer.html",
    "editorial-policy.html", "privacy.html", "sitemap.html", "terms.html",
}

CALCULATOR_PAGES = {
    "index.html", "lumpsum.html", "step-up.html", "goal.html",
    "ppf-calculator.html", "epf-calculator.html", "swp-calculator.html",
    "emi-calculator.html", "fd-calculator.html", "income-tax-calculator.html",
    "gratuity-calculator.html", "gst-calculator.html", "compound-interest-calculator.html",
    "nps-calculator.html", "hra-calculator.html", "in-hand-salary-calculator.html",
    "cagr-calculator.html", "simple-interest-calculator.html", "inflation-calculator.html",
    "budget-planner.html", "8th-pay-commission-salary-calculator-fitment-factor.html",
    "recurring-deposit-rd-calculator-guide-india.html", "stock-average-calculator-guide-india.html",
}


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip_depth = 0
        self.in_main = False
        self.main_depth = 0
        self.all_text = []
        self.main_text = []
        self.h1s = []
        self.h2s = []
        self.h3s = []
        self.bolds = []
        self.cur_tag = None
        self.cur_buf = []

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t in ("script", "style", "noscript", "svg"):
            self.skip_depth += 1
            return
        if t == "main":
            self.in_main = True
            self.main_depth = 1
        elif self.in_main:
            self.main_depth += 1
        if t in ("h1", "h2", "h3", "strong", "b") and self.skip_depth == 0:
            self.cur_tag = t
            self.cur_buf = []

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in ("script", "style", "noscript", "svg"):
            if self.skip_depth > 0:
                self.skip_depth -= 1
            return
        if self.cur_tag == t:
            txt = " ".join("".join(self.cur_buf).split())
            if txt:
                if t == "h1":
                    self.h1s.append(txt)
                elif t == "h2":
                    self.h2s.append(txt)
                elif t == "h3":
                    self.h3s.append(txt)
                elif t in ("strong", "b"):
                    self.bolds.append(txt)
            self.cur_tag = None
            self.cur_buf = []
        if self.in_main:
            self.main_depth -= 1
            if self.main_depth <= 0 or t == "main":
                self.in_main = False
                self.main_depth = 0

    def handle_data(self, data):
        if self.skip_depth > 0:
            return
        self.all_text.append(data)
        if self.in_main:
            self.main_text.append(data)
        if self.cur_tag:
            self.cur_buf.append(data)


def infer_target_keyword(filename, title, h1):
    if filename == "index.html":
        return "sip calculator india"
    slug = filename[:-5].replace("-", " ")
    # Clean common suffixes for a human search keyword
    slug = re.sub(r"\b(complete guide|guide|explained|2026|india)\b", "", slug).strip()
    slug = re.sub(r"\s+", " ", slug)
    if not slug:
        slug = filename[:-5].replace("-", " ")
    return slug


def classify_page(filename):
    if filename in UTILITY_PAGES:
        return "utility"
    if filename in CALCULATOR_PAGES:
        return "calculator"
    return "article"


def audit_page(filepath):
    filename = os.path.basename(filepath)
    page_type = classify_page(filename)
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()

    parser = TextExtractor()
    parser.feed(html)

    body_text = " ".join((" ".join(parser.main_text or parser.all_text)).split())
    words = re.findall(r"[A-Za-z0-9₹%]+(?:[-'][A-Za-z0-9]+)*", body_text)
    word_count = len(words)

    # Head extraction
    head_end = html.lower().find("</head>")
    head = html[:head_end] if head_end != -1 else html[:3000]

    title_m = re.search(r"<title>(.*?)</title>", head, re.IGNORECASE | re.DOTALL)
    title = " ".join(title_m.group(1).split()) if title_m else ""

    desc_m = re.search(
        r'<meta\b[^>]*name=["\']description["\'][^>]*content=["\']([^"\']*)["\']'
        r'|<meta\b[^>]*content=["\']([^"\']*)["\'][^>]*name=["\']description["\']',
        head,
        re.IGNORECASE,
    )
    meta_desc = (desc_m.group(1) or desc_m.group(2) or "").strip() if desc_m else ""

    canon_m = re.search(
        r'<link\b[^>]*rel=["\']canonical["\'][^>]*href=["\']([^"\']*)["\']'
        r'|<link\b[^>]*href=["\']([^"\']*)["\'][^>]*rel=["\']canonical["\']',
        head,
        re.IGNORECASE,
    )
    canonical = (canon_m.group(1) or canon_m.group(2) or "").strip() if canon_m else ""

    # AdSense exact checks
    has_adsense_script = (
        f"https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={EXPECTED_ADSENSE_CLIENT}" in head
        and 'crossorigin="anonymous"' in head
    )
    has_exact_adsense_meta = (
        f'<meta name="google-adsense-account" content="{EXPECTED_ADSENSE_CLIENT}">' in head
        or (
            EXPECTED_ADSENSE_CLIENT in head
            and 'google-adsense-account' in head
        )
    )
    exact_adsense_meta_strict = f'<meta name="google-adsense-account" content="{EXPECTED_ADSENSE_CLIENT}">' in head

    # GSC & GA4 checks
    has_gsc = EXPECTED_GSC_TOKEN in head and "google-site-verification" in head
    has_ga4 = EXPECTED_GA4_ID in head and "googletagmanager.com/gtag/js" in head

    # Robots indexability
    noindex = bool(re.search(r'name=["\']robots["\'][^>]*noindex|noindex[^>]*name=["\']robots["\']', head, re.IGNORECASE))

    # Schema / AEO / GEO
    json_ld_blocks = re.findall(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.IGNORECASE | re.DOTALL)
    valid_schemas = 0
    schema_types = []
    for block in json_ld_blocks:
        try:
            data = json.loads(block)
            valid_schemas += 1
            if isinstance(data, dict):
                if "@type" in data:
                    schema_types.append(str(data["@type"]))
                if "@graph" in data and isinstance(data["@graph"], list):
                    for item in data["@graph"]:
                        if isinstance(item, dict) and "@type" in item:
                            schema_types.append(str(item["@type"]))
        except Exception:
            pass

    has_quick_answer = bool(re.search(r"quick-answer|key-takeaway|tldr|summary-box|direct-answer", html, re.IGNORECASE))
    has_faq_section = bool(re.search(r"frequently asked|faq-item|faq-list|FAQPage|<details", html, re.IGNORECASE))
    has_table = "<table" in html.lower()
    has_author_bio = bool(re.search(r"author-bio-card|author-box|Tejas Waghmare", html, re.IGNORECASE))
    has_disclaimer = bool(re.search(r"SEBI|educational|not.*investment.*advice", html, re.IGNORECASE))

    # AI-ism / Humanizer scan (on main body text)
    ai_buzz_hits = {}
    for pat in AI_BUZZWORDS:
        found = re.findall(pat, body_text, re.IGNORECASE)
        if found:
            key = pat.replace(r"\b", "")
            ai_buzz_hits[key] = len(found)

    filler_hits = {}
    for pat in FILLER_PATTERNS:
        found = re.findall(pat, body_text, re.IGNORECASE)
        if found:
            key = pat.replace(r"\b", "")
            filler_hits[key] = len(found)

    em_dash_count = body_text.count("—") + body_text.count("--")
    emoji_count = len(EMOJI_RE.findall(body_text))
    smart_quote_count = len(SMART_QUOTES_RE.findall(body_text))
    total_ai_flags = (
        sum(ai_buzz_hits.values())
        + sum(filler_hits.values())
        + max(0, em_dash_count - 2)
        + emoji_count
        + (1 if smart_quote_count > 6 else 0)
    )

    h1 = parser.h1s[0] if parser.h1s else ""
    target_kw = infer_target_keyword(filename, title, h1)
    kw_tokens = [w for w in target_kw.split() if len(w) > 2]
    kw_in_desc = sum(1 for w in kw_tokens if w.lower() in meta_desc.lower()) >= max(1, len(kw_tokens) // 2) if kw_tokens else True
    kw_in_title = sum(1 for w in kw_tokens if w.lower() in title.lower()) >= max(1, len(kw_tokens) // 2) if kw_tokens else True

    # Collect specific issues
    issues = []
    if not has_adsense_script:
        issues.append("missing_or_nonstandard_adsense_script")
    if not exact_adsense_meta_strict:
        issues.append("nonstandard_adsense_meta_format")
    if not has_gsc:
        issues.append("missing_gsc_verification")
    if not has_ga4:
        issues.append("missing_ga4")
    if filename != "404.html" and noindex:
        issues.append("unexpected_noindex")
    if not title or len(title) < 25 or len(title) > 68:
        issues.append(f"title_length_issue({len(title)})")
    if "..." in title:
        issues.append("truncated_title_ellipsis")
    if not meta_desc or len(meta_desc) < 120 or len(meta_desc) > 165:
        issues.append(f"meta_desc_length_issue({len(meta_desc)})")
    if "..." in meta_desc:
        issues.append("truncated_meta_desc_ellipsis")
    if not kw_in_desc and filename != "404.html":
        issues.append("target_keyword_weak_in_meta_desc")
    if len(parser.h1s) != 1:
        issues.append(f"h1_count_issue({len(parser.h1s)})")
    if filename != "404.html" and (not canonical or ".html" in canonical):
        issues.append("canonical_issue")
    if valid_schemas == 0 and filename != "404.html":
        issues.append("missing_json_ld_schema")

    # AdSense Low Value Content risks
    if page_type == "article" and word_count < 1100:
        issues.append(f"thin_article_content({word_count}w)")
    elif page_type == "calculator" and word_count < 600:
        issues.append(f"thin_calculator_explainer({word_count}w)")
    elif page_type == "utility" and filename != "404.html" and word_count < 200:
        issues.append(f"thin_utility_page({word_count}w)")

    if page_type == "article" and not has_faq_section:
        issues.append("missing_faq_for_aeo")
    if page_type == "article" and not has_table:
        issues.append("missing_data_table")
    if page_type in ("article", "calculator") and not has_author_bio:
        issues.append("missing_author_eeat")
    if page_type in ("article", "calculator") and not has_disclaimer:
        issues.append("missing_ymyl_disclaimer")

    # Humanizer flags
    if sum(ai_buzz_hits.values()) > 0:
        issues.append(f"ai_buzzwords({sum(ai_buzz_hits.values())})")
    if sum(filler_hits.values()) > 0:
        issues.append(f"ai_filler_phrases({sum(filler_hits.values())})")
    if em_dash_count > 3:
        issues.append(f"em_dash_overuse({em_dash_count})")
    if emoji_count > 0:
        issues.append(f"emojis_in_content({emoji_count})")
    if smart_quote_count > 6:
        issues.append(f"smart_quotes({smart_quote_count})")

    # Compute 0-100 quality score
    score = 100
    penalties = {
        "missing_or_nonstandard_adsense_script": 15,
        "nonstandard_adsense_meta_format": 3,
        "missing_gsc_verification": 15,
        "missing_ga4": 15,
        "unexpected_noindex": 25,
        "canonical_issue": 10,
        "missing_json_ld_schema": 8,
        "target_keyword_weak_in_meta_desc": 5,
        "missing_faq_for_aeo": 5,
        "missing_data_table": 4,
        "missing_author_eeat": 10,
        "missing_ymyl_disclaimer": 10,
        "truncated_title_ellipsis": 8,
        "truncated_meta_desc_ellipsis": 8,
    }
    for iss in issues:
        base = iss.split("(")[0]
        if base in penalties:
            score -= penalties[base]
        elif base == "title_length_issue":
            score -= 5
        elif base == "meta_desc_length_issue":
            score -= 6
        elif base == "h1_count_issue":
            score -= 8
        elif base.startswith("thin_"):
            score -= 18
        elif base == "ai_buzzwords":
            score -= min(15, sum(ai_buzz_hits.values()) * 2)
        elif base == "ai_filler_phrases":
            score -= min(10, sum(filler_hits.values()) * 2)
        elif base == "em_dash_overuse":
            score -= min(8, (em_dash_count - 3))
        elif base == "emojis_in_content":
            score -= min(8, emoji_count)
        elif base == "smart_quotes":
            score -= 3

    score = max(0, score)

    return {
        "file": filename,
        "type": page_type,
        "target_keyword": target_kw,
        "title": title,
        "title_len": len(title),
        "meta_description": meta_desc,
        "meta_desc_len": len(meta_desc),
        "canonical": canonical,
        "word_count": word_count,
        "h1_count": len(parser.h1s),
        "h1": h1,
        "h2_count": len(parser.h2s),
        "bold_count": len(parser.bolds),
        "adsense_script_ok": has_adsense_script,
        "adsense_meta_strict_ok": exact_adsense_meta_strict,
        "gsc_ok": has_gsc,
        "ga4_ok": has_ga4,
        "noindex": noindex,
        "schema_types": schema_types,
        "has_quick_answer": has_quick_answer,
        "has_faq": has_faq_section,
        "has_table": has_table,
        "has_author_bio": has_author_bio,
        "has_disclaimer": has_disclaimer,
        "ai_buzzwords": ai_buzz_hits,
        "ai_fillers": filler_hits,
        "em_dash_count": em_dash_count,
        "emoji_count": emoji_count,
        "smart_quote_count": smart_quote_count,
        "total_ai_flags": total_ai_flags,
        "issues": issues,
        "score": score,
    }


def audit_site_files():
    site_checks = {}

    # ads.txt
    if os.path.exists("ads.txt"):
        with open("ads.txt", "r", encoding="utf-8") as f:
            ads_txt = f.read().strip()
        site_checks["ads_txt_ok"] = ads_txt == EXPECTED_ADS_TXT
        site_checks["ads_txt_content"] = ads_txt
    else:
        site_checks["ads_txt_ok"] = False

    # robots.txt
    if os.path.exists("robots.txt"):
        with open("robots.txt", "r", encoding="utf-8") as f:
            rob = f.read()
        site_checks["robots_txt_ok"] = "Sitemap:" in rob and "GPTBot" in rob and "ClaudeBot" in rob
        site_checks["robots_mediapartners_ok"] = "Mediapartners-Google" in rob
    else:
        site_checks["robots_txt_ok"] = False
        site_checks["robots_mediapartners_ok"] = False

    # sitemap.xml
    if os.path.exists("sitemap.xml"):
        with open("sitemap.xml", "r", encoding="utf-8") as f:
            sm = f.read()
        locs = re.findall(r"<loc>(.*?)</loc>", sm)
        site_checks["sitemap_url_count"] = len(locs)
        site_checks["sitemap_unique_count"] = len(set(locs))
        site_checks["sitemap_has_duplicates"] = len(locs) != len(set(locs))
    else:
        site_checks["sitemap_url_count"] = 0

    # llms.txt
    if os.path.exists("llms.txt"):
        with open("llms.txt", "r", encoding="utf-8") as f:
            llms = f.read()
        site_checks["llms_txt_exists"] = True
        site_checks["llms_txt_clean_urls"] = ".html" not in llms
    else:
        site_checks["llms_txt_exists"] = False
        site_checks["llms_txt_clean_urls"] = False

    return site_checks


def run_audit(output_prefix="baseline_audit"):
    html_files = sorted(glob.glob("*.html"))
    results = [audit_page(f) for f in html_files]
    site_checks = audit_site_files()

    # Check duplicate titles and descriptions across entire site
    title_counts = Counter(r["title"] for r in results if r["title"])
    desc_counts = Counter(r["meta_description"] for r in results if r["meta_description"])
    dup_titles = {k: v for k, v in title_counts.items() if v > 1}
    dup_descs = {k: v for k, v in desc_counts.items() if v > 1}

    for r in results:
        if r["title"] in dup_titles:
            r["issues"].append("duplicate_title")
            r["score"] = max(0, r["score"] - 10)
        if r["meta_description"] in dup_descs:
            r["issues"].append("duplicate_meta_description")
            r["score"] = max(0, r["score"] - 10)

    avg_score = round(sum(r["score"] for r in results) / len(results), 2) if results else 0
    total_ai_flags = sum(r["total_ai_flags"] for r in results)
    pages_with_ai_flags = sum(1 for r in results if r["total_ai_flags"] > 0)
    thin_pages = [r["file"] for r in results if any(i.startswith("thin_") for i in r["issues"])]
    nonstandard_adsense_meta = sum(1 for r in results if not r["adsense_meta_strict_ok"])
    missing_adsense_script = sum(1 for r in results if not r["adsense_script_ok"])
    missing_gsc = sum(1 for r in results if not r["gsc_ok"])
    missing_ga4 = sum(1 for r in results if not r["ga4_ok"])
    desc_len_issues = sum(1 for r in results if any(i.startswith("meta_desc_length_issue") for i in r["issues"]))
    title_len_issues = sum(1 for r in results if any(i.startswith("title_length_issue") for i in r["issues"]))

    summary = {
        "timestamp": datetime.now().isoformat(),
        "total_pages": len(results),
        "average_score": avg_score,
        "total_ai_flags": total_ai_flags,
        "pages_with_ai_flags": pages_with_ai_flags,
        "thin_pages_count": len(thin_pages),
        "thin_pages": thin_pages,
        "duplicate_titles": len(dup_titles),
        "duplicate_descriptions": len(dup_descs),
        "missing_adsense_script": missing_adsense_script,
        "nonstandard_adsense_meta": nonstandard_adsense_meta,
        "missing_gsc": missing_gsc,
        "missing_ga4": missing_ga4,
        "title_length_issues": title_len_issues,
        "meta_desc_length_issues": desc_len_issues,
        "site_checks": site_checks,
    }

    os.makedirs("reports", exist_ok=True)
    json_path = os.path.join("reports", f"{output_prefix}.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump({"summary": summary, "pages": results}, f, indent=2, ensure_ascii=False)

    # Also write concise Markdown summary
    md_path = os.path.join("reports", f"{output_prefix}.md")
    lines = [
        f"# Calculatorship Site Audit Report ({output_prefix})",
        f"- **Generated:** {summary['timestamp']}",
        f"- **Total HTML Pages:** {summary['total_pages']}",
        f"- **Average Quality Score:** {summary['average_score']} / 100",
        f"- **Total AI-Slop / Humanizer Flags:** {summary['total_ai_flags']} across {summary['pages_with_ai_flags']} pages",
        f"- **Thin Content Risk Pages:** {summary['thin_pages_count']}",
        f"- **Duplicate Titles / Descriptions:** {summary['duplicate_titles']} / {summary['duplicate_descriptions']}",
        f"- **AdSense Script Missing:** {summary['missing_adsense_script']} | **Non-Exact AdSense Meta Format:** {summary['nonstandard_adsense_meta']}",
        f"- **GSC Missing:** {summary['missing_gsc']} | **GA4 Missing:** {summary['missing_ga4']}",
        f"- **Title Length Issues:** {summary['title_length_issues']} | **Meta Desc Length Issues:** {summary['meta_desc_length_issues']}",
        f"- **Site Config:** `ads.txt`={site_checks.get('ads_txt_ok')}, `robots.txt`={site_checks.get('robots_txt_ok')}, `Mediapartners-Google`={site_checks.get('robots_mediapartners_ok')}, `sitemap.xml` URLs={site_checks.get('sitemap_url_count')}, `llms.txt` clean URLs={site_checks.get('llms_txt_clean_urls')}",
        "",
        "## Phase Breakdown (10 Pages Per Phase)",
    ]

    # Order phases cleanly: Core calculators & hubs first, then articles alphabetically
    ordered = sorted(
        results,
        key=lambda r: (
            0 if r["file"] == "index.html" else (1 if r["type"] == "calculator" else (2 if r["type"] == "utility" and r["file"] != "404.html" else (3 if r["type"] == "article" else 4))),
            r["file"],
        ),
    )

    for p_idx in range(0, len(ordered), 10):
        batch = ordered[p_idx : p_idx + 10]
        phase_num = (p_idx // 10) + 1
        lines.append(f"\n### Phase {phase_num} (Pages {p_idx+1}–{p_idx+len(batch)})")
        lines.append("| # | Page | Type | Target Keyword | Words | AI Flags | Score | Key Issues |")
        lines.append("|---|---|---|---|---:|---:|---:|---|")
        for idx, r in enumerate(batch, start=p_idx + 1):
            iss_str = ", ".join(r["issues"][:4]) if r["issues"] else "None"
            lines.append(
                f"| {idx} | `{r['file']}` | {r['type']} | {r['target_keyword']} | {r['word_count']} | {r['total_ai_flags']} | {r['score']} | {iss_str} |"
            )

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(json.dumps(summary, indent=2))
    return summary, results


if __name__ == "__main__":
    prefix = sys.argv[1] if len(sys.argv) > 1 else "baseline_audit"
    run_audit(prefix)
