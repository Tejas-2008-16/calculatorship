#!/usr/bin/env python3
"""Inject JSON-LD schema (Article, BreadcrumbList, optional FAQPage) into article and calculator pages."""

import argparse
import json
import re
from datetime import datetime
from pathlib import Path
from bs4 import BeautifulSoup

SKIP_FILES = {
    "index.html",
    "404.html",
    "about.html",
    "author.html",
    "blog.html",
    "calculators.html",
    "contact.html",
    "cookies.html",
    "corrections.html",
    "disclaimer.html",
    "editorial-policy.html",
    "privacy.html",
    "sitemap.html",
    "styleguide.html",
    "terms.html",
}

TOOL_SLUGS = {
    "sip.html",
    "lumpsum.html",
    "step-up.html",
    "goal.html",
}

MONTH_MAP = {
    "january": "01", "jan": "01",
    "february": "02", "feb": "02",
    "march": "03", "mar": "03",
    "april": "04", "apr": "04",
    "may": "05",
    "june": "06", "jun": "06",
    "july": "07", "jul": "07",
    "august": "08", "aug": "08",
    "september": "09", "sep": "09", "sept": "09",
    "october": "10", "oct": "10",
    "november": "11", "nov": "11",
    "december": "12", "dec": "12",
}


def parse_date_str(s: str) -> str | None:
    s = s.strip()
    # YYYY-MM-DD
    m = re.search(r"\b(\d{4}-\d{2}-\d{2})\b", s)
    if m:
        return m.group(1)
    # DD Month YYYY
    m = re.search(r"\b(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})\b", s)
    if m and m.group(2).lower() in MONTH_MAP:
        return f"{m.group(3)}-{MONTH_MAP[m.group(2).lower()]}-{int(m.group(1)):02d}"
    # Month DD, YYYY
    m = re.search(r"\b([A-Za-z]+)\s+(\d{1,2}),?\s+(\d{4})\b", s)
    if m and m.group(1).lower() in MONTH_MAP:
        return f"{m.group(3)}-{MONTH_MAP[m.group(1).lower()]}-{int(m.group(2)):02d}"
    return None


def extract_dates(soup: BeautifulSoup) -> tuple[str | None, str | None]:
    # Search visible text (excluding script/style)
    for tag in soup(["script", "style"]):
        tag.decompose()
    text = soup.get_text(" ", strip=True)

    pub_date = None
    mod_date = None

    for m in re.finditer(r"(Published|Updated|Last reviewed)\s*:?\s*([^\n·|•]{4,35})", text, re.IGNORECASE):
        label = m.group(1).lower()
        parsed = parse_date_str(m.group(2))
        if not parsed:
            continue
        if label == "published" and not pub_date:
            pub_date = parsed
        elif label in ("updated", "last reviewed") and not mod_date:
            mod_date = parsed

    if pub_date and not mod_date:
        mod_date = pub_date
    elif mod_date and not pub_date:
        pub_date = mod_date

    return pub_date, mod_date


def extract_faqs(soup: BeautifulSoup) -> list[dict]:
    faqs = []
    # 1. <details> with <summary>
    for det in soup.find_all("details"):
        summary = det.find("summary")
        if not summary:
            continue
        q = summary.get_text(" ", strip=True)
        # Clone or extract answer text excluding summary
        ans_parts = []
        for child in det.children:
            if child is summary:
                continue
            txt = child.get_text(" ", strip=True) if hasattr(child, "get_text") else str(child).strip()
            if txt:
                ans_parts.append(txt)
        a = " ".join(ans_parts).strip()
        if q and a:
            faqs.append({
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            })
    if faqs:
        return faqs

    # 2. .faq-item blocks
    for item in soup.find_all(class_=re.compile(r"\bfaq-item\b", re.I)):
        q_el = item.find(["h3", "h4", "button", "summary"]) or item.find(class_=re.compile(r"faq-q", re.I))
        a_el = item.find(["p", "div"], class_=re.compile(r"faq-a", re.I)) or item.find("p")
        if q_el and a_el and q_el is not a_el:
            q = q_el.get_text(" ", strip=True)
            a = a_el.get_text(" ", strip=True)
            if q and a:
                faqs.append({
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                })
    return faqs


def is_tool_page(fname: str, soup: BeautifulSoup) -> bool:
    if fname in TOOL_SLUGS or "calculator" in fname:
        return True
    return bool(soup.find(["input", "select"]))


def process_file(path: Path, dry_run: bool) -> tuple[str, str]:
    fname = path.name
    html = path.read_text(encoding="utf-8", errors="replace")

    if re.search(r'<script\b[^>]*type=["\']application/ld\+json["\']', html, re.IGNORECASE):
        return ("skipped", "already has JSON-LD")

    soup = BeautifulSoup(html, "html.parser")
    if not soup.head:
        return ("skipped", "no <head> tag")

    h1 = soup.find("h1")
    headline = h1.get_text(" ", strip=True) if h1 else ""
    if not headline:
        title_tag = soup.find("title")
        headline = title_tag.get_text(" ", strip=True) if title_tag else fname.replace(".html", "")

    meta_desc = soup.find("meta", attrs={"name": re.compile(r"^description$", re.I)})
    description = meta_desc.get("content", "").strip() if meta_desc else ""

    canon_tag = soup.find("link", attrs={"rel": re.compile(r"^canonical$", re.I)})
    slug = fname[:-5] if fname.endswith(".html") else fname
    canonical = canon_tag.get("href", "").strip() if canon_tag else f"https://www.calculatorship.in/{slug}"

    # Extract dates on a copy so we don't mutate soup
    date_soup = BeautifulSoup(html, "html.parser")
    pub_date, mod_date = extract_dates(date_soup)

    article_obj = {
        "@type": "Article",
        "headline": headline,
        "description": description,
        "author": {
            "@type": "Person",
            "name": "Tejas Waghmare",
            "url": "https://www.calculatorship.in/author",
        },
        "publisher": {
            "@type": "Organization",
            "name": "Calculatorship",
            "logo": {
                "@type": "ImageObject",
                "url": "https://www.calculatorship.in/logo.svg",
            },
        },
        "mainEntityOfPage": canonical,
    }
    if pub_date:
        article_obj["datePublished"] = pub_date
    if mod_date:
        article_obj["dateModified"] = mod_date

    tool = is_tool_page(fname, soup)
    mid_name = "Calculators" if tool else "Blog"
    mid_url = "https://www.calculatorship.in/calculators" if tool else "https://www.calculatorship.in/blog"

    breadcrumb_obj = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
            {"@type": "ListItem", "position": 2, "name": mid_name, "item": mid_url},
            {"@type": "ListItem", "position": 3, "name": headline, "item": canonical},
        ],
    }

    graph = [article_obj, breadcrumb_obj]
    faqs = extract_faqs(soup)
    if faqs:
        graph.append({
            "@type": "FAQPage",
            "mainEntity": faqs,
        })

    payload = {
        "@context": "https://schema.org",
        "@graph": graph,
    }
    json_str = json.dumps(payload, ensure_ascii=False, indent=2)
    # Validate JSON
    json.loads(json_str)

    script_block = f'<script type="application/ld+json">\n{json_str}\n</script>\n</head>'
    new_html, count = re.subn(r"</head>", script_block, html, count=1, flags=re.IGNORECASE)
    if count == 0:
        return ("skipped", "could not locate </head>")

    if not dry_run:
        path.write_text(new_html, encoding="utf-8")

    note = "no date found" if not pub_date else "ok"
    return ("updated", note)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Do not modify files")
    parser.add_argument("--files", nargs="*", help="Optional specific files to process")
    args = parser.parse_args()

    root = Path(".")
    if args.files:
        targets = [root / f for f in args.files]
    else:
        targets = sorted(p for p in root.glob("*.html") if p.name not in SKIP_FILES)

    updated = 0
    skipped = []
    no_dates = []

    for p in targets:
        if not p.exists():
            skipped.append((p.name, "file not found"))
            continue
        status, reason = process_file(p, args.dry_run)
        if status == "updated":
            updated += 1
            if reason == "no date found":
                no_dates.append(p.name)
        else:
            skipped.append((p.name, reason))

    mode = "DRY RUN" if args.dry_run else "APPLIED"
    print(f"[{mode}] Pages updated: {updated}")
    print(f"[{mode}] Pages skipped: {len(skipped)}")
    for name, reason in skipped:
        print(f"  SKIP {name}: {reason}")
    if no_dates:
        print(f"[{mode}] Updated without dates ({len(no_dates)}):")
        for name in no_dates:
            print(f"  NO_DATE {name}")


if __name__ == "__main__":
    main()
