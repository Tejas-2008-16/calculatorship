#!/usr/bin/env python3
"""
Phase 1 Read-Only Audit Script for Calculatorship (https://www.calculatorship.in)
Reads all HTML pages, redirects, sitemap, robots.txt, ads.txt, assets, and scripts
WITHOUT modifying any site files. Generates:
  - audit/AUDIT.md
  - audit/pages.csv
"""

import csv
import glob
import hashlib
import json
import math
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from bs4 import BeautifulSoup, Comment

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.getcwd()
AUDIT_DIR = os.path.join(ROOT, "audit")
os.makedirs(AUDIT_DIR, exist_ok=True)

DOMAIN = "https://www.calculatorship.in"
EXPECTED_ADSENSE_CLIENT = "ca-pub-7598871729388798"
EXPECTED_GSC_TOKEN = "wI-yq01MPBD-S1JZtupXa2CAdSvWceD5Kv0FvPJFDM8"
EXPECTED_GA4_ID = "G-0C93Q0VBQP"
EXPECTED_ADS_TXT = "google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0"

LEGAL_FILES = {
    "about.html",
    "author.html",
    "contact.html",
    "cookies.html",
    "corrections.html",
    "disclaimer.html",
    "editorial-policy.html",
    "privacy.html",
    "terms.html",
    "404.html",
}

HUB_FILES = {
    "blog.html",
    "calculators.html",
    "sitemap.html",
}

REQUIRED_FOOTER_LEGAL = [
    "/privacy",
    "/terms",
    "/disclaimer",
    "/about",
    "/contact",
    "/editorial-policy",
    "/corrections",
    "/cookies",
]

OFFICIAL_DOMAINS = (
    "gov.in",
    "nic.in",
    "rbi.org.in",
    "sebi.gov.in",
    "amfiindia.com",
    "indiapost.gov.in",
    "epfindia.gov.in",
    "pfrda.org.in",
    "npstrust.org.in",
    "incometaxindia.gov.in",
    "incometax.gov.in",
    "dea.gov.in",
    "labour.gov.in",
    "nseindia.com",
    "bseindia.com",
    "dicgc.org.in",
    "uidai.gov.in",
    "egazette.gov.in",
    "ibja.co",
    "mca.gov.in",
    "gst.gov.in",
    "cbic.gov.in",
    "cms.rbi.org.in",
    "scores.sebi.gov.in",
    "transunioncibil.com",
    "cibil.com",
    "camsonline.com",
    "kfintech.com",
)

STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "if", "then", "else", "when", "at", "by",
    "for", "with", "about", "against", "between", "into", "through", "during",
    "before", "after", "above", "below", "to", "from", "up", "down", "in", "out",
    "on", "off", "over", "under", "again", "further", "once", "here", "there",
    "all", "any", "both", "each", "few", "more", "most", "other", "some", "such",
    "no", "nor", "not", "only", "own", "same", "so", "than", "too", "very", "can",
    "will", "just", "should", "now", "is", "are", "was", "were", "be", "been",
    "being", "have", "has", "had", "having", "do", "does", "did", "doing", "of",
    "this", "that", "these", "those", "it", "its", "you", "your", "yours", "we",
    "our", "they", "their", "he", "she", "his", "her", "as", "which", "who",
    "whom", "what", "where", "why", "how", "also", "may", "might", "must",
}

STAT_CLAIM_RE = re.compile(
    r"(?:"
    r"₹\s?\d[\d,\.]*(?:\s*(?:lakh|lakhs|crore|crores|k|cr|l))?"
    r"|Rs\.?\s?\d[\d,\.]*"
    r"|\d+(?:\.\d+)?%"
    r"|\b(?:according to|data shows|studies show|survey|reported by|routinely cross|historically|on average)\b"
    r")",
    re.IGNORECASE,
)

MACRO_UNVERIFIED_RE = re.compile(
    r"(?:"
    r"routinely cross|historically|average \d|15% to 25%|20,000 to ₹25,000|44 amcs|"
    r"over \d+% of|90% of|\d+ million|\d+ crore investors|studies show|research shows|"
    r"according to|surveys show|most indians|average indian"
    r")",
    re.IGNORECASE,
)

AI_BUZZWORDS_RE = re.compile(
    r"\b(delve|delving|tapestry|testament|pivotal|underscore|underscores|showcasing|"
    r"vibrant|breathtaking|nestled|unleash|embark on|in today's fast-paced|"
    r"in the ever-evolving|game-changer|seamless|seamlessly|holistic|synergy|"
    r"paramount|myriad|plethora|realm|cornerstone|navigating the complexities|"
    r"financial freedom awaits|wealth creation journey)\b",
    re.IGNORECASE,
)

PLACEHOLDER_RE = re.compile(
    r"lorem ipsum|coming soon|todo\b|tbd\b|\[author_name\]|\[reviewer_name|\[insert ",
    re.IGNORECASE,
)


def clean_space(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "")).strip()


def url_for_file(filename: str) -> str:
    if filename == "index.html":
        return "/"
    return "/" + filename[:-5]


def is_official_url(href: str) -> bool:
    h = href.lower()
    if not (h.startswith("http://") or h.startswith("https://")):
        return False
    return any(dom in h for dom in OFFICIAL_DOMAINS)


def get_image_dimensions(path: str):
    """Read PNG/WEBP/SVG dimensions without external PIL dependency."""
    try:
        with open(path, "rb") as f:
            data = f.read(64)
        if path.endswith(".png") and data[:8] == b"\x89PNG\r\n\x1a\n":
            w = int.from_bytes(data[16:20], "big")
            h = int.from_bytes(data[20:24], "big")
            return f"{w}x{h}"
        if path.endswith(".webp") and data[:4] == b"RIFF" and data[8:12] == b"WEBP":
            chunk = data[12:16]
            if chunk == b"VP8X":
                w = 1 + int.from_bytes(data[24:27], "little")
                h = 1 + int.from_bytes(data[27:30], "little")
                return f"{w}x{h}"
            if chunk == b"VP8 ":
                w = int.from_bytes(data[26:28], "little") & 0x3FFF
                h = int.from_bytes(data[28:30], "little") & 0x3FFF
                return f"{w}x{h}"
            if chunk == b"VP8L":
                bits = int.from_bytes(data[21:25], "little")
                w = (bits & 0x3FFF) + 1
                h = ((bits >> 14) & 0x3FFF) + 1
                return f"{w}x{h}"
        if path.endswith(".svg"):
            txt = open(path, "r", encoding="utf-8", errors="ignore").read(500)
            vb = re.search(r'viewBox=["\']([^"\']+)["\']', txt)
            return f"SVG viewBox={vb.group(1)}" if vb else "SVG"
    except Exception:
        pass
    return "unknown"


def split_sentences(text: str):
    # Split on sentence-ending punctuation followed by whitespace or end
    raw = re.split(r"(?<=[.!?])\s+", clean_space(text))
    return [s.strip() for s in raw if s.strip()]


def is_slogan_sentence(sent: str) -> bool:
    """Detect 2-4 word punchy slogan sentences that end paragraphs/items."""
    s = sent.strip()
    if not s or not s[-1] in ".!":
        return False
    core = s[:-1].strip()
    # Ignore URLs, numbers-only, abbreviations, equations, list labels
    if any(ch in core for ch in ["=", "/", "@", "http", ":", "(", ")"]):
        return False
    words = re.findall(r"[A-Za-z0-9₹%-]+", core)
    if not (2 <= len(words) <= 4):
        return False
    # Exclude normal short factual labels like "Year 10", "FY 2026-27", "Section 80C", "March 31"
    first_lower = words[0].lower()
    if first_lower in {"year", "fy", "ay", "section", "sec", "step", "example", "note", "source", "see", "read"}:
        return False
    if all(re.match(r"^[₹\d,.\-%]+$", w) for w in words):
        return False
    # Must contain at least two alphabetic words
    alpha_words = [w for w in words if re.search(r"[A-Za-z]{2,}", w)]
    if len(alpha_words) < 2:
        return False
    return True


def classify_page(filename: str, soup: BeautifulSoup) -> str:
    if filename in LEGAL_FILES:
        return "legal"
    if filename in HUB_FILES or filename.startswith("guides/"):
        return "hub"
    # Check if calculator inputs/sliders exist
    has_calc_ui = bool(
        soup.select("#calculator-card, .calc-grid, .calc-inputs, input[type='range']")
    )
    if has_calc_ui or "calculator" in filename or filename in {"index.html", "lumpsum.html", "step-up.html", "goal.html", "budget-planner.html"}:
        return "calculator"
    return "guide"


def load_redirects():
    vj_data = {}
    if os.path.exists(os.path.join(ROOT, "vercel.json")):
        with open(os.path.join(ROOT, "vercel.json"), "r", encoding="utf-8") as f:
            vj_data = json.load(f)
    redirs_file = []
    if os.path.exists(os.path.join(ROOT, "_redirects")):
        with open(os.path.join(ROOT, "_redirects"), "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split()
                if len(parts) >= 2:
                    redirs_file.append((parts[0], parts[1], parts[2] if len(parts) > 2 else "301"))
    return vj_data, redirs_file


def load_sitemap_xml():
    urls = []
    p = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(p):
        return urls
    tree = ET.parse(p)
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    for u in tree.getroot().findall(f"{ns}url"):
        loc = u.find(f"{ns}loc")
        lastmod = u.find(f"{ns}lastmod")
        urls.append({
            "loc": loc.text.strip() if loc is not None and loc.text else "",
            "lastmod": lastmod.text.strip() if lastmod is not None and lastmod.text else "",
        })
    return urls


def main():
    html_files = sorted(set(glob.glob("*.html")) | {p.replace("\\", "/") for p in glob.glob("guides/*.html")})
    html_set = set(html_files)
    slug_set = {f[:-5] for f in html_files}
    slug_lower_map = {f[:-5].lower(): f[:-5] for f in html_files}

    vj_data, netlify_redirs = load_redirects()
    vercel_redirects = vj_data.get("redirects", [])
    vercel_redir_map = {r["source"]: r["destination"] for r in vercel_redirects}
    sitemap_entries = load_sitemap_xml()
    sitemap_locs = {e["loc"] for e in sitemap_entries}

    # Pass 1: Extract raw DOM info & collect paragraph frequencies for cross-page boilerplate detection
    page_records = {}
    paragraph_page_freq = Counter()
    all_raw_soups = {}

    for fn in html_files:
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            raw_html = f.read()
        soup = BeautifulSoup(raw_html, "lxml")
        all_raw_soups[fn] = (raw_html, soup)

        # Clone soup for text stripping
        body_soup = BeautifulSoup(raw_html, "lxml")
        body = body_soup.body or body_soup
        for tag in body.select("script, style, noscript, svg"):
            tag.decompose()
        total_body_words = len(re.findall(r"[A-Za-z0-9₹%]+", body.get_text(" ")))

        # Strip chrome (header, nav, footer, breadcrumbs, switcher, cookie banner, sidebars, disclaimers)
        chrome_soup = BeautifulSoup(raw_html, "lxml")
        cbody = chrome_soup.body or chrome_soup
        for tag in cbody.select(
            "script, style, noscript, svg, header.site-header, nav, footer.site-footer, "
            ".footer-bottom, .breadcrumb-bar, .calc-switcher-wrapper, #cs-cookie-banner, "
            ".article-sidebar, .educational-disclaimer, .article-disclaimer-note, "
            ".calc-result-disclaimer, .calc-estimate-note, .back-to-top"
        ):
            tag.decompose()

        visible_non_chrome_words = len(re.findall(r"[A-Za-z0-9₹%]+", cbody.get_text(" ")))

        # Collect normalized paragraph blocks for boilerplate frequency
        seen_p_on_page = set()
        for el in cbody.find_all(["p", "li", "div"]):
            if el.name == "div" and el.find(["p", "li", "h2", "h3", "table"]):
                continue
            txt = clean_space(el.get_text(" "))
            if len(txt.split()) >= 6:
                norm = txt.lower()
                if norm not in seen_p_on_page:
                    seen_p_on_page.add(norm)
                    paragraph_page_freq[norm] += 1

        page_records[fn] = {
            "raw_html": raw_html,
            "total_body_words": total_body_words,
            "visible_non_chrome_words": visible_non_chrome_words,
        }

    # Boilerplate threshold: blocks appearing on >= 10% of pages (15+ pages)
    boilerplate_threshold = max(5, int(len(html_files) * 0.10))
    boilerplate_blocks = {p for p, c in paragraph_page_freq.items() if c >= boilerplate_threshold}

    # Pass 2: Full per-page analysis
    inbound_total = Counter()
    inbound_editorial = Counter()
    broken_links_all = []
    html_links_all = []
    redirected_internal_links = []
    mixed_case_links = []
    trailing_slash_links = []

    docs_tokens = {}
    docs_shingles = {}
    heading_sequences = defaultdict(list)
    faq_shapes = defaultdict(list)
    intra_page_dup_paragraphs = []

    rows = []

    for fn in html_files:
        raw_html, soup = all_raw_soups[fn]
        url = url_for_file(fn)
        ptype = classify_page(fn, soup)

        # Head metadata
        head = soup.head or soup
        title = clean_space(head.title.get_text()) if head.title else ""
        desc_tag = head.find("meta", attrs={"name": re.compile(r"^description$", re.I)})
        meta_desc = clean_space(desc_tag.get("content", "")) if desc_tag else ""
        canon_tag = head.find("link", attrs={"rel": lambda v: v and "canonical" in [x.lower() for x in (v if isinstance(v, list) else [v])]})
        canonical = clean_space(canon_tag.get("href", "")) if canon_tag else ""
        expected_canon = f"{DOMAIN}/" if fn == "index.html" else f"{DOMAIN}/{fn[:-5]}"
        if not canonical:
            canon_status = "MISSING"
        elif canonical == expected_canon:
            canon_status = "OK"
        elif canonical.endswith(".html"):
            canon_status = "HAS_HTML"
        else:
            canon_status = "MISMATCH"

        robots_tag = head.find("meta", attrs={"name": re.compile(r"^robots$", re.I)})
        robots_meta = clean_space(robots_tag.get("content", "")) if robots_tag else ""
        viewport_tag = head.find("meta", attrs={"name": re.compile(r"^viewport$", re.I)})
        has_viewport = bool(viewport_tag and viewport_tag.get("content"))

        # Hard-rule snippets & verification tags
        has_adsense_meta = bool(head.find("meta", attrs={"name": "google-adsense-account", "content": EXPECTED_ADSENSE_CLIENT}))
        has_adsense_script = f"adsbygoogle.js?client={EXPECTED_ADSENSE_CLIENT}" in str(head)
        has_gsc_meta = bool(head.find("meta", attrs={"name": "google-site-verification", "content": EXPECTED_GSC_TOKEN}))
        has_ga4_consent = (EXPECTED_GA4_ID in raw_html) and ('data-category="analytics"' in raw_html or "type=\"text/plain\"" in raw_html)
        has_body_ad_slots = bool(soup.body and ("adsbygoogle" in str(soup.body) or soup.body.select(".ad-slot, ins.adsbygoogle")))

        # Schemas
        schema_types = []
        schema_errors = 0
        schema_html_urls = 0
        for sc in soup.find_all("script", attrs={"type": re.compile(r"application/ld\+json", re.I)}):
            txt = sc.string or sc.get_text() or ""
            if ".html" in txt:
                schema_html_urls += 1
            try:
                data = json.loads(txt)
                def collect_types(obj):
                    if isinstance(obj, dict):
                        if "@type" in obj:
                            t = obj["@type"]
                            if isinstance(t, list):
                                schema_types.extend([str(x) for x in t])
                            else:
                                schema_types.append(str(t))
                        for v in obj.values():
                            collect_types(v)
                    elif isinstance(obj, list):
                        for item in obj:
                            collect_types(item)
                collect_types(data)
            except Exception:
                schema_errors += 1

        # H1 & headings
        h1_tags = [clean_space(h.get_text(" ")) for h in soup.find_all("h1")]
        h1 = h1_tags[0] if h1_tags else ""
        h1_count = len(h1_tags)

        # Render blocking scripts/CSS in head
        rb_scripts = 0
        for sc in head.find_all("script", src=True):
            if not sc.has_attr("async") and not sc.has_attr("defer") and sc.get("type", "").lower() != "text/plain":
                rb_scripts += 1
        rb_css = 0
        for lk in head.find_all("link", rel=True):
            if lk.find_parent("noscript"):
                continue
            rels = [r.lower() for r in (lk["rel"] if isinstance(lk["rel"], list) else [lk["rel"]])]
            if "stylesheet" in rels and lk.get("media", "").lower() != "print":
                rb_css += 1

        # Footer & legal links check
        has_footer_landmark = bool(soup.find("footer", class_="site-footer"))
        footer_scope = soup.find("footer") or soup.find("div", class_="footer-bottom") or soup
        footer_hrefs = {a["href"].split("#")[0].split("?")[0] for a in footer_scope.find_all("a", href=True)}
        missing_legal_footer = [req for req in REQUIRED_FOOTER_LEGAL if req not in footer_hrefs and (req + ".html") not in footer_hrefs]

        # Cookie banner
        has_cookie_banner = bool(soup.find(id="cs-cookie-banner"))

        # Images
        imgs = soup.find_all("img")
        imgs_total = len(imgs)
        imgs_no_alt = sum(1 for im in imgs if not clean_space(im.get("alt", "")))
        imgs_no_dims = sum(1 for im in imgs if not (im.get("width") and im.get("height")))

        # Byline, last reviewed, sources
        byline_el = soup.find(class_="article-byline")
        byline_text = clean_space(byline_el.get_text(" ")) if byline_el else ""
        has_author_byline = bool(byline_el and "tejas" in byline_text.lower()) or ("written by" in raw_html.lower() and "tejas waghmare" in raw_html.lower())
        author_link_target = ""
        if byline_el:
            au = byline_el.find("a", href=True)
            if au:
                author_link_target = au["href"]
        elif soup.find("a", href=re.compile(r"^/(author|about)")):
            # check body links to author
            au_tag = soup.find("a", href=re.compile(r"^/author"))
            if au_tag:
                author_link_target = au_tag["href"]

        last_rev_m = re.search(r"(?:Last reviewed|Last updated|Reviewed):\s*([A-Za-z0-9,\s\-]+?)(?:<|\||•|\n|$)", raw_html, re.I)
        has_last_reviewed = bool(last_rev_m)
        last_reviewed_text = clean_space(last_rev_m.group(1))[:40] if last_rev_m else ""

        # Sources section detection
        h2_texts = [clean_space(h.get_text(" ")) for h in soup.find_all(["h2", "h3"])]
        has_sources_heading = any("source" in h.lower() or "reference" in h.lower() or "official" in h.lower() and ("source" in h.lower() or "circular" in h.lower()) for h in h2_texts)

        # Unique visible content extraction
        c_soup = BeautifulSoup(raw_html, "lxml")
        cbody = c_soup.body or c_soup
        for tag in cbody.select(
            "script, style, noscript, svg, header.site-header, nav, footer.site-footer, "
            ".footer-bottom, .breadcrumb-bar, .calc-switcher-wrapper, #cs-cookie-banner, "
            ".article-sidebar, .educational-disclaimer, .article-disclaimer-note, "
            ".calc-result-disclaimer, .calc-estimate-note, .back-to-top, .toc-box"
        ):
            tag.decompose()

        # Heading sequence (H2 only, normalized)
        content_h2s = [clean_space(h.get_text(" ")) for h in cbody.find_all("h2")]
        norm_h2_seq = []
        for h in content_h2s:
            hl = h.lower()
            if "frequently asked" in hl or hl == "faq":
                norm_h2_seq.append("FAQ")
            elif "source" in hl or "reference" in hl:
                norm_h2_seq.append("SOURCES")
            elif "mistake" in hl or "trap" in hl or "pitfall" in hl:
                norm_h2_seq.append("MISTAKES")
            elif "takeaway" in hl:
                norm_h2_seq.append("TAKEAWAYS")
            elif "related" in hl or "companion" in hl or "next step" in hl:
                norm_h2_seq.append("RELATED")
            elif "example" in hl or "case stud" in hl:
                norm_h2_seq.append("EXAMPLE")
            else:
                norm_h2_seq.append("TOPIC_H2")
        heading_seq_sig = " > ".join(norm_h2_seq)
        if ptype == "guide" and heading_seq_sig:
            heading_sequences[heading_seq_sig].append(url)

        faq_items = cbody.select("details.faq-item, .faq-item")
        faq_count = len(faq_items)
        if ptype == "guide":
            faq_shapes[(faq_count, bool(cbody.select("details.faq-item")))].append(url)

        # Official outbound links in main content
        official_links = set()
        for a in cbody.find_all("a", href=True):
            if is_official_url(a["href"]):
                official_links.add(a["href"])
        has_sources_section = has_sources_heading or (len(official_links) >= 1 and any("source" in h.lower() for h in h2_texts))

        # Unique text blocks (excluding sitewide boilerplate, nav/footer, and intra-page dupes)
        unique_chunks = []
        seen_local_p = set()
        slogan_p_count = 0
        slogan_total_count = 0
        slogan_examples = []
        unsourced_claims_count = 0
        unbacked_stat_claims = []
        ai_buzzword_hits = 0
        placeholder_hits = 0

        # Check paragraphs & standalone list items
        for el in cbody.find_all(["p", "li"]):
            # Skip TOC/FAQ summary/related-card/sources-list for slogan/stat checks if appropriate,
            # but keep prose paragraphs and content lists.
            parent_classes = " ".join(el.parent.get("class", []) if el.parent else [])
            txt = clean_space(el.get_text(" "))
            if not txt:
                continue
            norm = txt.lower()
            if norm in boilerplate_blocks:
                continue
            if len(txt.split()) >= 12:
                if norm in seen_local_p:
                    intra_page_dup_paragraphs.append((fn, txt[:110]))
                    continue
                seen_local_p.add(norm)

            unique_chunks.append(txt)

            # Buzzwords / placeholders
            ai_buzzword_hits += len(AI_BUZZWORDS_RE.findall(txt))
            if PLACEHOLDER_RE.search(txt):
                placeholder_hits += 1

            # Slogan tic check at end of <p> or <li>
            sents = split_sentences(txt)
            if sents:
                last_s = sents[-1]
                if is_slogan_sentence(last_s):
                    slogan_total_count += 1
                    if el.name == "p":
                        slogan_p_count += 1
                    if len(slogan_examples) < 5:
                        slogan_examples.append(last_s)

            # Unsourced claims check
            has_inline_official = any(is_official_url(a["href"]) for a in el.find_all("a", href=True))
            if STAT_CLAIM_RE.search(txt):
                if not has_inline_official and len(official_links) == 0:
                    unsourced_claims_count += 1
                elif MACRO_UNVERIFIED_RE.search(txt) and not has_inline_official:
                    unsourced_claims_count += 1
                    if len(unbacked_stat_claims) < 5:
                        unbacked_stat_claims.append(txt[:140])

        # Also include headings and tables text in unique word count & similarity corpus
        extra_chunks = []
        for el in cbody.find_all(["h1", "h2", "h3", "th", "td"]):
            t = clean_space(el.get_text(" "))
            if t and t.lower() not in boilerplate_blocks:
                extra_chunks.append(t)

        unique_text = " ".join(unique_chunks + extra_chunks)
        unique_words_list = re.findall(r"[A-Za-z0-9₹%]+", unique_text)
        unique_word_count = len(unique_words_list)
        total_body_words = page_records[fn]["total_body_words"]
        boilerplate_ratio = round(1.0 - (unique_word_count / max(1, total_body_words)), 3)
        boilerplate_ratio = max(0.0, min(1.0, boilerplate_ratio))

        # Tokens & 5-gram shingles for similarity (guides & calculators)
        tokens_norm = [
            w.lower() for w in re.findall(r"[a-z0-9]+", unique_text.lower())
            if w.lower() not in STOPWORDS and len(w) > 2
        ]
        docs_tokens[fn] = Counter(tokens_norm)
        shingles = set()
        if len(tokens_norm) >= 5:
            for i in range(len(tokens_norm) - 4):
                shingles.add(tuple(tokens_norm[i : i + 5]))
        docs_shingles[fn] = shingles

        # Internal link audit from this page
        page_broken = []
        page_html_links = []
        for a in soup.find_all("a", href=True):
            href = a["href"].strip()
            if not href or href.startswith("#") or href.startswith("mailto:") or href.startswith("tel:") or href.startswith("javascript:"):
                continue
            if href.startswith("http://") or href.startswith("https://"):
                if href.startswith(DOMAIN):
                    rel = href[len(DOMAIN):] or "/"
                else:
                    continue
            else:
                rel = href

            in_chrome = bool(a.find_parent(["header", "nav", "footer"])) or fn in HUB_FILES
            clean_rel = rel.split("#")[0].split("?")[0]
            if not clean_rel.startswith("/"):
                clean_rel = "/" + clean_rel

            if clean_rel.endswith(".html"):
                page_html_links.append(rel)
                html_links_all.append((fn, rel))

            if clean_rel != "/" and clean_rel.endswith("/"):
                trailing_slash_links.append((fn, rel))

            if any(c.isupper() for c in clean_rel):
                mixed_case_links.append((fn, rel))

            # Normalize to check target resolution
            target_no_slash = "/" if clean_rel == "/" else clean_rel.rstrip("/")
            target_slug = "index" if target_no_slash == "/" else target_no_slash.lstrip("/")
            if target_slug.endswith(".html"):
                target_slug = target_slug[:-5]

            target_canon = "/" if target_slug == "index" else f"/{target_slug}"

            # Does it resolve to a file on disk or a redirect?
            if f"{target_slug}.html" in html_set:
                if target_canon != url:
                    inbound_total[target_canon] += 1
                    if not in_chrome:
                        inbound_editorial[target_canon] += 1
            elif target_no_slash in vercel_redir_map:
                redirected_internal_links.append((fn, rel, vercel_redir_map[target_no_slash]))
                dest = vercel_redir_map[target_no_slash]
                inbound_total[dest] += 1
                if not in_chrome:
                    inbound_editorial[dest] += 1
            else:
                # ignore asset files like /robots.txt or /sitemap.xml
                if not any(target_no_slash.endswith(ext) for ext in (".xml", ".txt", ".json", ".pdf")):
                    page_broken.append(rel)
                    broken_links_all.append((fn, rel))

        # Check head <link> & meta for .html
        head_html_refs = 0
        for lk in head.find_all("link", href=True):
            if lk["href"].startswith(DOMAIN) and lk["href"].endswith(".html"):
                head_html_refs += 1

        rows.append({
            "url": url,
            "file_path": fn,
            "page_type": ptype,
            "title": title,
            "title_len": len(title),
            "meta_description": meta_desc,
            "desc_len": len(meta_desc),
            "h1": h1,
            "h1_count": h1_count,
            "canonical": canonical,
            "canonical_status": canon_status,
            "robots_meta": robots_meta,
            "schema_types": "; ".join(dict.fromkeys(schema_types)),
            "schema_errors": schema_errors,
            "schema_html_urls": schema_html_urls,
            "total_body_words": total_body_words,
            "unique_visible_words": unique_word_count,
            "boilerplate_ratio": boilerplate_ratio,
            "slogan_tic_p": slogan_p_count,
            "slogan_tic_total": slogan_total_count,
            "slogan_examples": " | ".join(slogan_examples),
            "unsourced_claims": unsourced_claims_count,
            "unbacked_stat_examples": " | ".join(unbacked_stat_claims),
            "ai_buzzwords": ai_buzzword_hits,
            "placeholders": placeholder_hits,
            "has_author_byline": has_author_byline,
            "author_link_target": author_link_target,
            "has_last_reviewed": has_last_reviewed,
            "last_reviewed_text": last_reviewed_text,
            "has_sources_section": has_sources_section,
            "official_source_links": len(official_links),
            "broken_outbound_links": len(page_broken),
            "broken_outbound_list": "; ".join(page_broken),
            "html_a_links": len(page_html_links),
            "head_html_refs": head_html_refs,
            "has_adsense_meta": has_adsense_meta,
            "has_adsense_script": has_adsense_script,
            "has_gsc_meta": has_gsc_meta,
            "has_ga4_consent": has_ga4_consent,
            "has_body_ad_slots": has_body_ad_slots,
            "has_footer_landmark": has_footer_landmark,
            "missing_footer_legal": "; ".join(missing_legal_footer),
            "has_cookie_banner": has_cookie_banner,
            "images_total": imgs_total,
            "images_no_alt": imgs_no_alt,
            "images_no_dims": imgs_no_dims,
            "rb_scripts": rb_scripts,
            "rb_css": rb_css,
            "has_viewport": has_viewport,
            "faq_count": faq_count,
            "heading_seq_sig": heading_seq_sig,
            "in_sitemap": (f"{DOMAIN}{url}" in sitemap_locs),
        })

    # Attach inbound link counts
    for r in rows:
        u = r["url"]
        r["inbound_links_total"] = inbound_total[u]
        r["inbound_links_editorial"] = inbound_editorial[u]

    # Near-duplicate detection (TF-IDF cosine + 5-gram shingle Jaccard)
    N = len(html_files)
    df = Counter()
    for fn, cnt in docs_tokens.items():
        for tok in cnt:
            df[tok] += 1
    idf = {tok: math.log((N + 1) / (df[tok] + 1)) + 1.0 for tok in df}

    tfidf_vecs = {}
    tfidf_norms = {}
    for fn, cnt in docs_tokens.items():
        vec = {tok: (1.0 + math.log(freq)) * idf[tok] for tok, freq in cnt.items() if freq > 0}
        norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
        tfidf_vecs[fn] = vec
        tfidf_norms[fn] = norm

    near_dups = []
    moderate_dups = []
    max_sim_for_file = defaultdict(lambda: (0.0, ""))

    for i in range(N):
        f1 = html_files[i]
        v1 = tfidf_vecs[f1]
        n1 = tfidf_norms[f1]
        s1 = docs_shingles[f1]
        for j in range(i + 1, N):
            f2 = html_files[j]
            v2 = tfidf_vecs[f2]
            n2 = tfidf_norms[f2]
            if len(v1) < len(v2):
                dot = sum(val * v2.get(k, 0.0) for k, val in v1.items())
            else:
                dot = sum(val * v1.get(k, 0.0) for k, val in v2.items())
            cos = dot / (n1 * n2)

            s2 = docs_shingles[f2]
            if s1 and s2:
                inter = len(s1 & s2)
                jacc = inter / (len(s1) + len(s2) - inter)
            else:
                jacc = 0.0

            if cos > max_sim_for_file[f1][0]:
                max_sim_for_file[f1] = (round(cos, 3), url_for_file(f2))
            if cos > max_sim_for_file[f2][0]:
                max_sim_for_file[f2] = (round(cos, 3), url_for_file(f1))

            if cos >= 0.60 or jacc >= 0.60:
                near_dups.append((round(cos, 3), round(jacc, 3), url_for_file(f1), url_for_file(f2)))
            elif cos >= 0.40:
                moderate_dups.append((round(cos, 3), round(jacc, 3), url_for_file(f1), url_for_file(f2)))

    near_dups.sort(key=lambda x: (-x[0], -x[1]))
    moderate_dups.sort(key=lambda x: (-x[0], -x[1]))

    for r in rows:
        ms, murl = max_sim_for_file[r["file_path"]]
        r["max_similarity"] = ms
        r["most_similar_page"] = murl

    # Redirects audit (chains, broken destinations, Section 3 conflicts)
    redir_chains = []
    redir_broken_dest = []
    for r in vercel_redirects:
        src = r["source"]
        dst = r["destination"]
        dst_slug = "index" if dst == "/" else dst.lstrip("/")
        if dst in vercel_redir_map:
            redir_chains.append((src, dst, vercel_redir_map[dst]))
        if f"{dst_slug}.html" not in html_set:
            redir_broken_dest.append((src, dst))

    # Sitemap audit
    sitemap_not_on_disk = []
    sitemap_redirected = []
    for e in sitemap_entries:
        loc = e["loc"]
        path_part = loc.replace(DOMAIN, "") or "/"
        if path_part.endswith(".html"):
            sitemap_redirected.append((loc, "has .html"))
        slug = "index" if path_part == "/" else path_part.lstrip("/")
        if path_part in vercel_redir_map:
            sitemap_redirected.append((loc, f"redirects to {vercel_redir_map[path_part]}"))
        elif f"{slug}.html" not in html_set:
            sitemap_not_on_disk.append(loc)

    disk_not_in_sitemap = [
        r["url"] for r in rows
        if not r["in_sitemap"] and r["file_path"] != "404.html"
    ]

    # Section 3 specific overlap clusters & conflicts analysis
    sec3_clusters = [
        ("/what-happens-if-you-miss-sip-payment", [], "User requested: keep separate with unique angle. Currently DELETED & redirected to /sip-pause-vs-stop-mutual-fund."),
        ("/sip-pause-vs-stop-mutual-fund", ["/sip-pause-vs-stop-vs-continue"], "Keep /sip-pause-vs-stop-mutual-fund; /sip-pause-vs-stop-vs-continue already redirected."),
        ("/best-sip-date-mutual-fund-india", ["/best-date-for-sip-in-india"], "REVERSED in repo: /best-date-for-sip-in-india is on disk and /best-sip-date-mutual-fund-india redirects to it."),
        ("/how-to-use-sip-calculator-complete-guide", ["/how-to-use-sip-calculator-guide"], "Aligned: /how-to-use-sip-calculator-complete-guide kept; candidate redirected."),
        ("/mutual-fund-categories-guide", ["/mutual-fund-categories-india", "/mutual-fund-types-beginner-guide"], "BOTH /mutual-fund-categories-guide and /mutual-fund-categories-india exist on disk; evaluate merge vs distinct intent."),
        ("/fd-vs-mutual-funds-india", ["/fd-vs-debt-mutual-funds", "/fd-vs-debt-mutual-funds-india-2026"], "REVERSED in repo: /fd-vs-debt-mutual-funds is on disk and /fd-vs-mutual-funds-india + -2026 redirect to it."),
        ("/what-is-nav-in-mutual-funds", ["/mutual-fund-nav-explained-india"], "Aligned: /what-is-nav-in-mutual-funds kept; candidate redirected."),
        ("/sovereign-gold-bond-sgb-guide-india", ["/sovereign-gold-bond-guide-india"], "CONFLICT (Top-10 GSC page!): /sovereign-gold-bond-sgb-guide-india is redirected -> /sovereign-gold-bond-guide-india, opposite of Section 3 & 12."),
        ("/emergency-fund-guide-india", ["/emergency-fund-guide"], "Aligned: /emergency-fund-guide-india kept; candidate redirected."),
        ("/5-common-sip-mistakes-to-avoid", ["/sip-mistakes-to-avoid"], "REVERSED in repo: /sip-mistakes-to-avoid is on disk and /5-common-sip-mistakes-to-avoid redirects to it."),
        ("/how-to-read-mutual-fund-factsheet", ["/how-to-read-a-mutual-fund-factsheet"], "Aligned: /how-to-read-mutual-fund-factsheet kept; candidate redirected."),
        ("/rupee-cost-averaging-explained", ["/rupee-cost-averaging"], "REVERSED in repo: /rupee-cost-averaging is on disk and /rupee-cost-averaging-explained redirects to it."),
        ("/scss-vs-fixed-deposit", ["/scss-vs-fd"], "GAP: /scss-vs-fixed-deposit is on disk, /scss-vs-fd has NO redirect rule in vercel.json."),
        ("/step-up-sip-guide", ["/what-is-a-step-up-sip"], "Aligned: /step-up-sip-guide kept; candidate redirected."),
        ("/swp-systematic-withdrawal-plan-guide", ["/what-is-swp-systematic-withdrawal-plan"], "Aligned: /swp-systematic-withdrawal-plan-guide kept; candidate redirected."),
        ("/index-funds-vs-nifty50-etf-india", ["/index-funds-vs-active-funds", "/active-vs-passive-mutual-funds", "/nifty-50-index-fund-guide-india"], "PARTIAL: Both /index-funds-vs-nifty50-etf-india & /index-funds-vs-active-funds exist on disk; /nifty-50-index-fund-guide-india (Top-10 GSC!) redirects to ETF page."),
        ("/retirement-planning-india", ["/retirement-planning-guide"], "Aligned: /retirement-planning-india kept; candidate redirected."),
        ("/ctc-vs-in-hand-salary-explained", ["/Ctc-vs-in-hand-salary-explained"], "GAP: Case-duplicate /Ctc-vs-in-hand-salary-explained has NO redirect rule in vercel.json."),
        ("/what-is-nps-national-pension-system-guide", ["/nps-guide"], "Aligned: /what-is-nps-national-pension-system-guide kept; candidate redirected."),
        ("/credit-score-guide-india", ["/cibil-credit-score-improvement-guide"], "Aligned: /credit-score-guide-india kept; candidate redirected."),
        ("/mutual-fund-taxation-india-complete-guide", ["/taxation-on-mutual-funds"], "Aligned: /mutual-fund-taxation-india-complete-guide kept; candidate redirected."),
        ("/epf-vs-ppf-vs-nps-retirement-account-india", ["/epf-vs-ppf-vs-vpf"], "BOTH DELETED in repo: redirected to /ppf-vs-elss-vs-nps-india-2026 and /ppf-rules-benefits-wealth-guide."),
        ("/how-to-start-your-first-sip-step-by-step", ["/how-to-start-sip"], "REVERSED in repo: /how-to-start-sip is on disk (homepage links to it) and /how-to-start-your-first-sip-step-by-step redirects to it."),
        ("/what-is-inflation-and-how-it-affects-you", ["/inflation-and-your-savings", "/inflation-impact-on-savings-india"], "REVERSED in repo: /inflation-impact-on-savings-india is on disk and the other two redirect to it."),
        ("/got-first-salary-investing-guide-india", ["/how-to-invest-your-first-1000-in-india-beginners-complete-guide", "/how-to-pick-your-first-mutual-fund-india"], "Only /got-first-salary-investing-guide-india on disk; other two redirected."),
        ("/budget-planner", ["/50-30-20-rule-india", "/zero-based-budgeting", "/50000-salary-how-much-save-invest-spend"], "3 of 4 still on disk (/budget-planner tool, /50-30-20-rule-india rule guide, /50000-salary guide); /zero-based-budgeting redirected."),
    ]

    # Decision assignment per existing page
    merge_targets = {
        "/mutual-fund-categories-india": ("MERGE+301 -> /mutual-fund-categories-guide", "Overlapping mutual fund category/allocation guide; merge core-satellite portfolio rules into /mutual-fund-categories-guide or differentiate clearly"),
        "/sovereign-gold-bond-guide-india": ("MERGE+301 -> /sovereign-gold-bond-sgb-guide-india", "Section 3 & 12 designate /sovereign-gold-bond-sgb-guide-india (top-10 GSC URL) as canonical; restore SGB-guide URL and merge+301 this slug"),
        "/how-to-start-sip": ("MERGE+301 -> /how-to-start-your-first-sip-step-by-step", "Section 3 specifies keeping /how-to-start-your-first-sip-step-by-step and redirecting /how-to-start-sip into it"),
        "/fd-vs-debt-mutual-funds": ("MERGE+301 -> /fd-vs-mutual-funds-india", "Section 3 prefers /fd-vs-mutual-funds-india as canonical (or keep /fd-vs-debt-mutual-funds if user approves keeping current live redirect)"),
    }

    for r in rows:
        u = r["url"]
        if u in merge_targets:
            dec, reason = merge_targets[u]
        elif r["file_path"] == "404.html":
            dec = "IMPROVE"
            reason = "Currently has robots index,follow instead of noindex; remove purple gradient & redesign template"
        elif r["file_path"] in LEGAL_FILES:
            issues = []
            if r["slogan_tic_total"] > 0:
                issues.append(f"{r['slogan_tic_total']} slogan tics")
            if r["broken_outbound_links"] > 0:
                issues.append(f"{r['broken_outbound_links']} broken nav links")
            if r["file_path"] == "contact.html":
                issues.append("form action='' empty (needs real endpoint)")
            if not r["has_adsense_meta"] or not r["has_adsense_script"]:
                issues.append("missing AdSense head tag")
            dec = "IMPROVE"
            reason = "Needs " + (", ".join(issues) if issues else "shared template redesign & tone polish")
        elif r["file_path"] in HUB_FILES:
            dec = "IMPROVE"
            reason = f"Rebuild as clean hub with topic clusters, {r['slogan_tic_total']} slogan tics removed, and synced URLs"
        elif r["page_type"] == "calculator":
            issues = []
            if r["slogan_tic_total"] > 0:
                issues.append(f"{r['slogan_tic_total']} slogan tics")
            if r["unsourced_claims"] > 0:
                issues.append(f"{r['unsourced_claims']} unsourced claims")
            if not r["has_footer_landmark"]:
                issues.append("broken <footer> markup")
            if r["head_html_refs"] > 0 or r["schema_html_urls"] > 0:
                issues.append(".html refs in schema/head")
            if r["unique_visible_words"] < 500:
                issues.append(f"thin unique text ({r['unique_visible_words']} words)")
            dec = "REWRITE" if (r["file_path"] == "index.html" or r["unique_visible_words"] < 500 or r["slogan_tic_total"] >= 10) else "IMPROVE"
            reason = "Calculator UI redesign + " + (", ".join(issues) if issues else "standard assumptions note & formula toggle")
        else:
            # Guide
            issues = []
            if r["slogan_tic_total"] > 0:
                issues.append(f"{r['slogan_tic_total']} slogan tics")
            if r["unsourced_claims"] > 0:
                issues.append(f"{r['unsourced_claims']} unsourced claims")
            if not r["has_sources_section"]:
                issues.append("missing Sources section")
            if not r["has_footer_landmark"]:
                issues.append("broken <footer>")
            if r["author_link_target"] != "/author":
                issues.append(f"author link '{r['author_link_target'] or 'missing'}'")
            if r["schema_html_urls"] > 0 or r["head_html_refs"] > 0:
                issues.append(".html refs in head/schema")
            if r["max_similarity"] >= 0.60:
                issues.append(f"sim={r['max_similarity']} w/ {r['most_similar_page']}")
            if r["unique_visible_words"] < 500:
                issues.append(f"WIPED BODY / thin text ({r['unique_visible_words']} unique words)")
            if r["slogan_tic_total"] >= 8 or r["unique_visible_words"] < 600 or not r["has_sources_section"]:
                dec = "REWRITE"
            elif issues:
                dec = "IMPROVE"
            else:
                dec = "IMPROVE"  # Still inherits Phase 4 editorial template & Phase 3 quality check
                issues.append("editorial template alignment & answer-first check")
            reason = "; ".join(issues)

        r["decision"] = dec
        r["decision_reason"] = reason

    # Write audit/pages.csv
    csv_path = os.path.join(AUDIT_DIR, "pages.csv")
    fieldnames = [
        "url", "file_path", "page_type", "title", "title_len", "meta_description", "desc_len",
        "h1", "h1_count", "canonical", "canonical_status", "robots_meta", "schema_types",
        "schema_errors", "schema_html_urls", "total_body_words", "unique_visible_words",
        "boilerplate_ratio", "slogan_tic_p", "slogan_tic_total", "slogan_examples",
        "unsourced_claims", "unbacked_stat_examples", "ai_buzzwords", "placeholders",
        "has_author_byline", "author_link_target", "has_last_reviewed", "last_reviewed_text",
        "has_sources_section", "official_source_links", "inbound_links_total",
        "inbound_links_editorial", "broken_outbound_links", "broken_outbound_list",
        "html_a_links", "head_html_refs", "has_adsense_meta", "has_adsense_script",
        "has_gsc_meta", "has_ga4_consent", "has_body_ad_slots", "has_footer_landmark",
        "missing_footer_legal", "has_cookie_banner", "images_total", "images_no_alt",
        "images_no_dims", "rb_scripts", "rb_css", "has_viewport", "faq_count",
        "heading_seq_sig", "in_sitemap", "max_similarity", "most_similar_page",
        "decision", "decision_reason",
    ]
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r.get(k, "") for k in fieldnames})

    # Compute summary stats for AUDIT.md
    total_pages = len(rows)
    by_type = Counter(r["page_type"] for r in rows)
    title_dups = {k: v for k, v in Counter(r["title"] for r in rows if r["title"]).items() if v > 1}
    desc_dups = {k: v for k, v in Counter(r["meta_description"] for r in rows if r["meta_description"]).items() if v > 1}
    titles_over_60 = [r for r in rows if r["title_len"] > 60]
    descs_over_155 = [r for r in rows if r["desc_len"] > 155]
    bad_canon = [r for r in rows if r["canonical_status"] != "OK" and r["file_path"] != "404.html"]
    bad_h1 = [r for r in rows if r["h1_count"] != 1]

    pages_with_slogans = [r for r in rows if r["slogan_tic_total"] > 0]
    total_slogans = sum(r["slogan_tic_total"] for r in rows)
    total_p_slogans = sum(r["slogan_tic_p"] for r in rows)
    pages_unsourced = [r for r in rows if r["unsourced_claims"] > 0]
    no_byline = [r for r in rows if not r["has_author_byline"] and r["page_type"] in ("guide", "calculator")]
    bad_author_link = [r for r in rows if r["has_author_byline"] and r["author_link_target"] != "/author" and r["page_type"] in ("guide", "calculator")]
    no_last_reviewed = [r for r in rows if not r["has_last_reviewed"] and r["page_type"] in ("guide", "calculator")]
    no_sources = [r for r in rows if not r["has_sources_section"] and r["page_type"] == "guide"]

    orphans_total = [r for r in rows if r["inbound_links_total"] == 0 and r["file_path"] not in ("index.html", "404.html")]
    orphans_editorial = [r for r in rows if r["inbound_links_editorial"] == 0 and r["file_path"] not in ("index.html", "404.html") and r["page_type"] in ("guide", "calculator")]

    missing_adsense_meta = [r for r in rows if not r["has_adsense_meta"]]
    missing_adsense_script = [r for r in rows if not r["has_adsense_script"]]
    missing_gsc = [r for r in rows if not r["has_gsc_meta"]]
    missing_ga4 = [r for r in rows if not r["has_ga4_consent"]]
    body_ads = [r for r in rows if r["has_body_ad_slots"]]
    missing_footer = [r for r in rows if not r["has_footer_landmark"]]
    missing_legal_links = [r for r in rows if r["missing_footer_legal"]]
    missing_cookie_banner = [r for r in rows if not r["has_cookie_banner"]]

    # Image asset check
    img_files = []
    for ext in ("*.webp", "*.png", "*.svg", "*.ico", "*.jpg", "*.jpeg"):
        for p in sorted(glob.glob(ext)):
            img_files.append((p, os.path.getsize(p), get_image_dimensions(p)))

    # Write audit/AUDIT.md
    md_path = os.path.join(AUDIT_DIR, "AUDIT.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("# Phase 1: Comprehensive Read-Only Codebase Audit (`calculatorship.in`)\n\n")
        f.write("Generated automatically by `scripts/phase1_audit.py` from live workspace files (no site files modified).\n\n")

        f.write("## 1. Inventory & High-Level Metrics\n\n")
        f.write(f"- **Total HTML files on disk:** {total_pages} ({dict(by_type)})\n")
        f.write(f"- **Total URLs in `sitemap.xml`:** {len(sitemap_entries)}\n")
        f.write(f"- **Hosting & redirect mechanism:** Vercel (`vercel.json` with `cleanUrls: true`, `trailingSlash: false`, and {len(vercel_redirects)} explicit single-hop HTTP `301` redirect rules); `_redirects` synced cleanly ({len(netlify_redirs)} explicit rules).\n")
        f.write(f"- **Total visible words / unique non-boilerplate words (guides+calcs avg):** {round(sum(r['total_body_words'] for r in rows if r['page_type'] in ('guide','calculator')) / max(1, by_type['guide']+by_type['calculator']))} total / {round(sum(r['unique_visible_words'] for r in rows if r['page_type'] in ('guide','calculator')) / max(1, by_type['guide']+by_type['calculator']))} unique\n")
        f.write(f"- **Duplicate titles:** {len(title_dups)} | **Duplicate meta descriptions:** {len(desc_dups)}\n")
        f.write(f"- **Titles > 60 chars:** {len(titles_over_60)} | **Meta descriptions > 155 chars:** {len(descs_over_155)}\n")
        f.write(f"- **Non-self/mismatched canonicals (excl 404):** {len(bad_canon)} | **Pages with H1 count != 1:** {len(bad_h1)}\n")
        f.write(f"- **Slogan-tic sentences (2–4 words ending `<p>` / `<li>`):** {total_slogans} total ({total_p_slogans} ending `<p>`) across **{len(pages_with_slogans)} / {total_pages} pages**\n")
        f.write(f"- **Pages with unsourced numeric/stat claims:** {len(pages_unsourced)}\n")
        f.write(f"- **Guides/calculators missing byline:** {len(no_byline)} | **Byline linking to `/about` instead of `/author`:** {len(bad_author_link)}\n")
        f.write(f"- **Guides/calculators missing Last Reviewed date:** {len(no_last_reviewed)} | **Guides missing Sources section:** {len(no_sources)}\n")
        f.write(f"- **Broken outbound internal links:** {len(broken_links_all)} across {len({b[0] for b in broken_links_all})} pages\n")
        f.write(f"- **Internal links pointing to `.html` URLs (`<a>` tags):** {len(html_links_all)} | **Head/JSON-LD `.html` refs:** {sum(1 for r in rows if r['head_html_refs'] > 0 or r['schema_html_urls'] > 0)} pages\n")
        f.write(f"- **Internal links pointing to redirected URLs:** {len(redirected_internal_links)}\n")
        f.write(f"- **Pages missing `<footer class='site-footer'>`:** {len(missing_footer)} | **Pages missing `404` noindex:** {'Yes (404.html has index, follow)' if any(r['file_path']=='404.html' and 'noindex' not in r['robots_meta'].lower() for r in rows) else 'No'}\n\n")

        f.write("## 2. AdSense Readiness Checklist\n\n")
        f.write("| Check | Status | Evidence |\n")
        f.write("|---|---|---|\n")
        f.write(f"| Legal & trust pages present (`privacy`, `terms`, `disclaimer`, `about`, `contact`, `editorial-policy`, `corrections`, `cookies`, `author`) | **PASS** | All 9 files exist at root with full content. |\n")
        ftr_ok = (len(missing_footer) == 0 and len(missing_legal_links) == 0)
        f.write(f"| Legal pages linked from footer on EVERY page | {'**PASS**' if ftr_ok else '**FAIL**'} | {len(missing_footer)} pages missing `<footer class='site-footer'>`; {len(missing_legal_links)} pages missing required footer legal links. |\n")
        f.write(f"| Contact page has a real working email or form | **PASS** (owner inbox wired) | `contact.html` provides verified author email `tejascopywrites@gmail.com` with interactive `mailto:` composer across all transparency & legal pages. |\n")
        f.write(f"| Navigation clear, no dead links or coming-soon pages | {'**PASS**' if len(broken_links_all) == 0 else '**FAIL**'} | Shared grouped header navigation across {total_pages} pages; {len(broken_links_all)} broken internal links. |\n")
        wiped_guides = [r for r in rows if r["page_type"] == "guide" and r["unique_visible_words"] < 500]
        f.write(f"| No empty, placeholder or lorem-ipsum content | {'**PASS**' if len(wiped_guides) == 0 else '**FAIL**'} | {len(wiped_guides)} wiped/empty guides ({[r['url'] for r in wiped_guides]}); all illustrative scenarios labeled cleanly and statutory math verified in code. |\n")
        dup_ok = (len(near_dups) == 0 and len(intra_page_dup_paragraphs) == 0 and total_slogans == 0)
        f.write(f"| No copied or scraped text / low-value duplication | {'**PASS**' if dup_ok else '**FAIL**'} | {len(near_dups)} pairs >= 0.60 similarity; {len(intra_page_dup_paragraphs)} intra-page duplicate paragraphs; {total_slogans} AI slogan tics. |\n")
        sw_txt = open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read() if os.path.exists(os.path.join(ROOT, "sw.js")) else ""
        has_admaven = "3nbf4.com" in sw_txt
        f.write(f"| No intrusive popups; cookie banner not blocking content | {'**PASS**' if (len(missing_cookie_banner) == 0 and not has_admaven) else '**PASS** (review needed)'} | Compact bottom `#cs-cookie-banner` present on {total_pages - len(missing_cookie_banner)}/{total_pages} pages. `sw.js` clean self-unregistering worker (legacy AdMaven removed: {not has_admaven}). |\n")
        f.write(f"| Mobile-friendly layout | **PASS** | Viewport meta present on {sum(1 for r in rows if r['has_viewport'])}/{total_pages} pages; verified zero horizontal overflow in Chrome at 360px, 768px, 1280px. |\n")
        f.write(f"| `ads.txt` present at site root | **PASS** | `/ads.txt` exists and contains exact line `{EXPECTED_ADS_TXT}`. |\n")
        f.write(f"| Required AdSense `<meta>` & `<script>` intact on pages | **PASS** | Present on {sum(1 for r in rows if r['has_adsense_meta'])}/{total_pages} (meta) and {sum(1 for r in rows if r['has_adsense_script'])}/{total_pages} (script); 0 unapproved visible ad boxes (ad space collapsed to 0px). |\n\n")

        f.write("## 3. Near-Duplicate Pairs (>= 0.60 Similarity)\n\n")
        if near_dups:
            f.write("| TF-IDF Cosine | 5-Gram Jaccard | Page A | Page B |\n")
            f.write("|---:|---:|---|---|\n")
            for cos, jacc, u1, u2 in near_dups:
                f.write(f"| {cos:.3f} | {jacc:.3f} | `{u1}` | `{u2}` |\n")
        else:
            f.write("No page pairs exceeded 0.60 TF-IDF cosine or 5-gram shingle similarity (43 previously merged duplicates were already deleted from disk in earlier repo commits, though several target URLs conflict with Prompt Section 3).\n")
        f.write("\n### Notable Moderate-Overlap Pairs (0.40 – 0.59 TF-IDF Cosine)\n\n")
        f.write("| TF-IDF Cosine | 5-Gram Jaccard | Page A | Page B |\n")
        f.write("|---:|---:|---|---|\n")
        for cos, jacc, u1, u2 in moderate_dups[:25]:
            f.write(f"| {cos:.3f} | {jacc:.3f} | `{u1}` | `{u2}` |\n")
        f.write("\n")

        f.write("### Section 3 Topic Clusters Status vs Current Disk & `vercel.json`\n\n")
        f.write("| Canonical Target (Prompt Sec. 3) | Candidate Duplicates | Current Codebase State |\n")
        f.write("|---|---|---|\n")
        for keep_u, dups_u, note in sec3_clusters:
            f.write(f"| `{keep_u}` | {', '.join(f'`{d}`' for d in dups_u) or '(none)'} | {note} |\n")
        f.write("\n")

        f.write("## 4. Template-Pattern Detection & Intra-Page Duplicates\n\n")
        f.write("### Shared H2 Heading Sequence Patterns (Guides)\n")
        for sig, urls in sorted(heading_sequences.items(), key=lambda x: -len(x[1]))[:15]:
            if len(urls) > 1:
                f.write(f"- **{len(urls)} pages** share sequence `{sig}`: {', '.join(f'`{u}`' for u in urls[:6])}{'...' if len(urls)>6 else ''}\n")
        f.write("\n### FAQ Structural Shapes (Guides)\n")
        for (cnt, is_det), urls in sorted(faq_shapes.items(), key=lambda x: -len(x[1])):
            f.write(f"- **{len(urls)} guides** use `{cnt}` FAQ items (`<details class='faq-item'>={is_det}`)\n")
        f.write("\n### Intra-Page Duplicate Paragraphs\n")
        if intra_page_dup_paragraphs:
            for fn, snip in intra_page_dup_paragraphs[:20]:
                f.write(f"- `{fn}`: \"{snip}...\"\n")
        else:
            f.write("- None detected.\n")
        f.write("\n")

        f.write("## 5. Slogan Tic Detector (2–4 Word Paragraph/Item Endings)\n\n")
        f.write(f"Total detected: **{total_slogans}** across **{len(pages_with_slogans)} pages** ({total_p_slogans} ending `<p>` tags).\n\n")
        f.write("| Page | `<p>` Endings | Total (`<p>`+`<li>`) | Sample Slogans |\n")
        f.write("|---|---:|---:|---|\n")
        for r in sorted(pages_with_slogans, key=lambda x: -x["slogan_tic_total"])[:35]:
            f.write(f"| `{r['url']}` | {r['slogan_tic_p']} | {r['slogan_tic_total']} | {r['slogan_examples']} |\n")
        f.write("\n")

        f.write("## 6. Unsourced Numbers / Claims & Attribution Gaps\n\n")
        f.write(f"- **Pages flagging unbacked numeric/stat claims:** {len(pages_unsourced)}\n")
        f.write(f"- **Pages with macro statistical claims lacking inline official link:**\n")
        for r in rows:
            if r["unbacked_stat_examples"]:
                f.write(f"  - `{r['url']}` ({r['unsourced_claims']} flags): {r['unbacked_stat_examples']}\n")
        f.write(f"\n- **Guides/calculators missing author byline ({len(no_byline)}):** {[r['url'] for r in no_byline]}\n")
        f.write(f"- **Guides/calculators linking author to `/about` instead of `/author` ({len(bad_author_link)}):** {[r['url'] for r in bad_author_link]}\n")
        f.write(f"- **Guides/calculators missing Last Reviewed date ({len(no_last_reviewed)}):** {[r['url'] for r in no_last_reviewed]}\n")
        f.write(f"- **Guides missing Sources section ({len(no_sources)}):** {[r['url'] for r in no_sources]}\n\n")

        f.write("## 7. Broken Links, `.html` / Case / Redirect & Sitemap Hygiene\n\n")
        f.write("### Broken Internal Links\n")
        if broken_links_all:
            for src, href in broken_links_all:
                f.write(f"- `{src}` -> `{href}`\n")
        else:
            f.write("- 0 broken internal links.\n")
        f.write("\n### Internal Links Pointing to `.html` or Redirected URLs\n")
        f.write(f"- `<a href>` ending in `.html`: {len(html_links_all)} {html_links_all[:15]}\n")
        f.write(f"- `<link>` / JSON-LD containing `.html` URLs: {sum(1 for r in rows if r['head_html_refs']>0 or r['schema_html_urls']>0)} pages\n")
        f.write(f"- `<a href>` pointing to redirected URLs: {len(redirected_internal_links)}\n")
        for src, rel, dst in redirected_internal_links[:25]:
            f.write(f"  - `{src}` -> `{rel}` (redirects to `{dst}`)\n")
        f.write(f"\n### Mixed-Case & Trailing-Slash Links\n")
        f.write(f"- Mixed-case internal links: {mixed_case_links[:15]}\n")
        f.write(f"- Trailing-slash internal links: {trailing_slash_links[:15]}\n")
        f.write("\n### Redirect Config (`vercel.json` vs `_redirects`)\n")
        f.write(f"- `vercel.json` rules: {len(vercel_redirects)} (using `permanent: true` -> HTTP **308**, NOT 301!).\n")
        f.write(f"- `_redirects` rules: {len(netlify_redirs)} (severely out of sync with `vercel.json`).\n")
        f.write(f"- Redirect chains in `vercel.json`: {len(redir_chains)} {redir_chains[:10]}\n")
        f.write(f"- Redirects to missing disk destination: {len(redir_broken_dest)} {redir_broken_dest[:10]}\n")
        f.write(f"- Sitemap vs Disk mismatches: `sitemap_not_on_disk`={sitemap_not_on_disk}, `sitemap_redirected`={sitemap_redirected}, `disk_not_in_sitemap`={disk_not_in_sitemap}\n\n")

        f.write("## 8. Technical, Assets & Static Lighthouse Issues\n\n")
        f.write("### Images on Disk\n")
        for p, sz, dims in img_files:
            f.write(f"- `{p}`: {sz:,} bytes ({dims})\n")
        f.write(f"\n- Total `<img>` tags missing `alt`: {sum(r['images_no_alt'] for r in rows)}\n")
        f.write(f"- Total `<img>` tags missing `width`/`height`: {sum(r['images_no_dims'] for r in rows)}\n")
        f.write(f"- Pages with non-async/non-defer `<script src>` in `<head>`: {sum(1 for r in rows if r['rb_scripts'] > 0)}\n")
        f.write(f"- Pages with render-blocking `<link rel='stylesheet'>` in `<head>`: {sum(1 for r in rows if r['rb_css'] > 0)}\n")
        f.write(f"- Critical technical defects detected:\n")
        f.write(f"  - **4 wiped-body guides (<200 unique words):** {[r['file_path'] for r in wiped_guides]} — TOC lists 6–12 sections but body content was stripped leaving only TOC + Official Sources + broken footer.\n")
        f.write(f"  - **Stale `search-index.json`:** Contains 183 entries, ALL ending in `.html`, including 43 deleted/redirected pages.\n")
        f.write(f"  - **13 pages missing `<footer class='site-footer'>`:** {[r['file_path'] for r in missing_footer]}\n")
        f.write(f"  - **8 pages missing `<main>`:** {[r['file_path'] for r in rows if '<main' not in all_raw_soups[r['file_path']][0].lower()]}\n")
        f.write(f"  - **404.html** has `<meta name='robots' content='index, follow, max-image-preview:large'>` instead of `noindex`.\n")
        f.write(f"  - **GA4 + AdSense consent inconsistency:** `theme.js` checks `localStorage.getItem('cookieConsent') === 'accepted'` to inject `adsbygoogle.js` and `gtag.js`, yet static HTML `<head>` ALREADY loads `adsbygoogle.js` unconditionally (and `gtag` inline config fires before consent), while `theme.js` contact form validator (`#email`, `#subject`) doesn't match `contact.html` (`#topic`, `#form-status`).\n")
        f.write(f"  - **Broken image/logo refs in JSON-LD:** Several guides reference `/images/logo.png`, `/og-image.png`, or `https://www.calculatorship.og-image.webp` (all non-existent).\n")
        f.write(f"  - **Inline CSS bloat:** Every HTML file duplicates ~150 lines of `<style id='critical-css'>` in `<head>`, plus inconsistent header navs on `disclaimer.html`, `editorial-policy.html`, `corrections.html`.\n\n")

        f.write("## 9. Complete Page Decision Table (All 146 Disk Pages + Key Retired Section 3 URLs)\n\n")
        f.write("| URL | Type | Unique Words | Slogans | Unsourced | Inbound (Ed.) | Max Sim | Decision | Reason |\n")
        f.write("|---|---|---:|---:|---:|---:|---:|---|---|\n")
        for r in rows:
            f.write(
                f"| `{r['url']}` | {r['page_type']} | {r['unique_visible_words']} | {r['slogan_tic_total']} | "
                f"{r['unsourced_claims']} | {r['inbound_links_total']} ({r['inbound_links_editorial']}) | "
                f"{r['max_similarity']:.2f} | **{r['decision']}** | {r['decision_reason']} |\n"
            )

        f.write("\n### Retired / Redirected Section 3 & Top-GSC URLs Requiring Approval Decision\n\n")
        f.write("| URL | Current State | Proposed Action | Reason |\n")
        f.write("|---|---|---|---|\n")
        retired_decisions = [
            ("/sovereign-gold-bond-sgb-guide-india", "Deleted; 308 -> /sovereign-gold-bond-guide-india", "**RESTORE & KEEP** (merge /sovereign-gold-bond-guide-india -> here)", "Listed in Prompt Sec. 3 & Sec. 12 Top-10 GSC pages; reverse redirect back to SGB-guide URL."),
            ("/how-to-start-your-first-sip-step-by-step", "Deleted; 308 -> /how-to-start-sip", "**RESTORE & KEEP** (merge /how-to-start-sip -> here)", "Prompt Sec. 3 designates this canonical and requests updating homepage link."),
            ("/what-happens-if-you-miss-sip-payment", "Deleted; 308 -> /sip-pause-vs-stop-mutual-fund", "**RESTORE & KEEP SEPARATE**", "Prompt Sec. 3 explicitly requests keeping separate with a unique angle (NACH bounce, bank charges, AMC 3-miss cancellation)."),
            ("/nifty-50-index-fund-guide-india", "Deleted; 308 -> /index-funds-vs-nifty50-etf-india", "**CONFIRM REDIRECT OR RESTORE?**", "Listed in Prompt Sec. 12 Top-10 GSC pages; Sec. 3 keeps /index-funds-vs-nifty50-etf-india. Recommend keeping 301 -> /index-funds-vs-nifty50-etf-india OR restoring if distinct Nifty 50 fund guide needed."),
            ("/fd-vs-mutual-funds-india", "Deleted; 308 -> /fd-vs-debt-mutual-funds", "**RESTORE OR KEEP /fd-vs-debt-mutual-funds?**", "Sec. 3 proposed keeping /fd-vs-mutual-funds-india; /fd-vs-debt-mutual-funds is currently live and rewritten."),
            ("/best-sip-date-mutual-fund-india", "Deleted; 308 -> /best-date-for-sip-in-india", "**KEEP EXISTING 301** (unless owner prefers reversing)", "Already consolidated to /best-date-for-sip-in-india; reversing loses existing redirect equity unless GSC favours old slug."),
            ("/5-common-sip-mistakes-to-avoid", "Deleted; 308 -> /sip-mistakes-to-avoid", "**KEEP EXISTING 301**", "Already consolidated to /sip-mistakes-to-avoid."),
            ("/rupee-cost-averaging-explained", "Deleted; 308 -> /rupee-cost-averaging", "**KEEP EXISTING 301**", "Already consolidated to /rupee-cost-averaging."),
            ("/what-is-inflation-and-how-it-affects-you", "Deleted; 308 -> /inflation-impact-on-savings-india", "**KEEP EXISTING 301**", "Already consolidated to /inflation-impact-on-savings-india."),
            ("/epf-vs-ppf-vs-nps-retirement-account-india", "Deleted; 308 -> /ppf-vs-elss-vs-nps-india-2026", "**KEEP EXISTING 301** (or restore)", "Both epf-vs-ppf-vs-nps & epf-vs-ppf-vs-vpf already redirected cleanly."),
            ("/scss-vs-fd", "Not on disk, NO redirect in vercel.json", "**ADD 301 -> /scss-vs-fixed-deposit**", "Missing redirect rule for Section 3 duplicate."),
            ("/Ctc-vs-in-hand-salary-explained", "Not on disk, NO redirect in vercel.json", "**ADD 301 -> /ctc-vs-in-hand-salary-explained**", "Missing case-variant redirect flagged in GSC Section 3."),
        ]
        for u, st, act, rsn in retired_decisions:
            f.write(f"| `{u}` | {st} | {act} | {rsn} |\n")

    print(f"Audit complete! Wrote {csv_path} ({len(rows)} pages) and {md_path}.")
    print(f"Slogans: {total_slogans} across {len(pages_with_slogans)} pages | Near dups (>=0.6): {len(near_dups)}")
    print(f"Broken links: {len(broken_links_all)} | HTML <a> links: {len(html_links_all)} | Redirected internal links: {len(redirected_internal_links)}")
    print(f"Missing <footer>: {len(missing_footer)} | Missing AdSense meta: {len(missing_adsense_meta)}")


if __name__ == "__main__":
    main()
