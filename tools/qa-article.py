#!/usr/bin/env python3
"""Article QA checker against docs/ARTICLE-SPEC.md.

Usage:
  python tools/qa-article.py <file.html> [--no-net]
  python tools/qa-article.py --all [--no-net]
"""

import argparse
import glob
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from bs4 import BeautifulSoup

BANNED_PHRASES = [
    "in today's fast-paced world",
    "navigating the",
    "delve",
    "landscape",
    "unlock",
    "game-changer",
    "it's important to note",
    "in conclusion",
    "comprehensive guide",
    "whether you're a beginner or",
    "ultimate guide",
    "journey",
]

PLACEHOLDER_PATTERNS = [r"\[AUTHOR", r"\bTODO\b", r"\blorem\b"]
FICTIONAL_NAMES = [r"\bRohan\b", r"\bPriya\b", r"\bAmit\b", r"\bSuresh\b", r"\bAnjali\b", r"\bRahul\b", r"Illustrative example, not a real person"]

OFFICIAL_DOMAINS = (
    "incometax.gov.in",
    "incometaxindia.gov.in",
    "sebi.gov.in",
    "rbi.org.in",
    "amfiindia.com",
    "indiapost.gov.in",
    "npscra.nsdl.co.in",
    "epfindia.gov.in",
    "nsdl.co.in",
    "cdslindia.com",
    "nseindia.com",
    "bseindia.com",
)


def extract_article_words(soup: BeautifulSoup):
    art = soup.find("article") or soup.find("main")
    if not art:
        return [], []
    text = art.get_text(" ", strip=True)
    words = re.findall(r"[a-zA-Z0-9₹%]+", text.lower())
    sents = [s.strip().lower() for s in re.split(r"[.!?]+", text) if len(s.strip().split()) >= 6]
    return words, sents


def build_corpus(exclude_file: Path):
    all_files = sorted(glob.glob("*.html") + glob.glob("guides/*.html"))
    ngram_map = {}
    sent_map = {}
    for f in all_files:
        p = Path(f)
        if p.resolve() == exclude_file.resolve():
            continue
        soup = BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser")
        words, sents = extract_article_words(soup)
        if len(words) >= 12:
            ngrams = {" ".join(words[i:i + 12]) for i in range(len(words) - 11)}
            ngram_map[f] = ngrams
        sent_map[f] = set(sents)
    return ngram_map, sent_map


def check_url_200(url: str) -> bool:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 Calculatorship-QA/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            return 200 <= resp.status < 400
    except Exception:
        return False


def qa_file(path: Path, check_net: bool = True):
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    results = []

    def add(rule: str, ok: bool, detail: str):
        results.append((rule, "PASS" if ok else "FAIL", detail))

    # 1. Word count (900-1800)
    art = soup.find("article") or soup.find("main")
    art_text = art.get_text(" ", strip=True) if art else ""
    wc = len(art_text.split())
    add("Word count (900-1800)", 900 <= wc <= 1800, f"{wc} words")

    # 2. One H1
    h1s = soup.find_all("h1")
    add("Single H1", len(h1s) == 1, f"{len(h1s)} H1(s)")

    # 3. Direct answer within first 80 words
    first_p = art.find("p") if art else None
    fp_words = len(first_p.get_text(" ", strip=True).split()) if first_p else 0
    add("Direct answer in first 80 words", 20 <= fp_words <= 80, f"Opening <p> has {fp_words} words")

    # 4. 3+ official sources with 200 status
    ext_links = []
    if art:
        for a in art.find_all("a", href=True):
            href = a["href"].strip()
            if href.startswith("http") and any(d in href for d in OFFICIAL_DOMAINS):
                ext_links.append(href)
    ext_links = list(dict.fromkeys(ext_links))
    if check_net and ext_links:
        ok_links = [u for u in ext_links if check_url_200(u)]
        add("3+ official sources (HTTP 200)", len(ok_links) >= 3, f"{len(ok_links)}/{len(ext_links)} returned 200")
    else:
        add("3+ official sources", len(ext_links) >= 3, f"{len(ext_links)} official links found")

    # 5. 1+ figure with caption
    figs = [f for f in (art.find_all("figure") if art else []) if f.find("figcaption") and f.find("figcaption").get_text(strip=True)]
    add("1+ figure with caption", len(figs) >= 1, f"{len(figs)} figure(s) with <figcaption>")

    # 6. Hero image with width/height/alt
    imgs = art.find_all("img") if art else []
    hero_ok = bool(imgs and imgs[0].get("width") and imgs[0].get("height") and imgs[0].get("alt"))
    add("Hero image (width/height/alt)", hero_ok, f"{len(imgs)} img(s) in article")

    # 7. Title < 60 chars and Description 140-155 chars
    title = soup.title.get_text(" ", strip=True) if soup.title else ""
    desc_el = soup.find("meta", attrs={"name": "description"})
    desc = desc_el["content"].strip() if desc_el and desc_el.get("content") else ""
    add("Title < 60 chars", 1 <= len(title) < 60, f"{len(title)} chars")
    add("Meta description 140-155 chars", 140 <= len(desc) <= 155, f"{len(desc)} chars")

    # 8. Banned phrases
    low = art_text.lower()
    banned_hits = [p for p in BANNED_PHRASES if p in low]
    add("No banned AI phrases", len(banned_hits) == 0, f"Hits: {banned_hits}" if banned_hits else "0 hits")

    # 9. Placeholders
    full_txt = soup.get_text(" ", strip=True)
    ph_hits = [pat for pat in PLACEHOLDER_PATTERNS if re.search(pat, full_txt, re.I)]
    add("No placeholders", len(ph_hits) == 0, f"Hits: {ph_hits}" if ph_hits else "0 hits")

    # 10. Fictional names
    fn_hits = [pat for pat in FICTIONAL_NAMES if re.search(pat, art_text)]
    add("No fictional names", len(fn_hits) == 0, f"Hits: {fn_hits}" if fn_hits else "0 hits")

    # 11. 3 to 5 contextual internal links inside <article>
    int_links = []
    if art:
        for a in art.find_all("a", href=True):
            h = a["href"].strip()
            if h.startswith("/") and not h.startswith("//"):
                int_links.append(h)
    add("3 to 5 internal links in article", 3 <= len(set(int_links)) <= 5, f"{len(set(int_links))} unique internal links")

    # 12. Valid JSON-LD (Article + BreadcrumbList)
    types = set()
    json_ok = True
    for sc in soup.find_all("script", attrs={"type": "application/ld+json"}):
        try:
            d = json.loads(sc.string or "{}")
            items = d.get("@graph", [d]) if isinstance(d, dict) else (d if isinstance(d, list) else [])
            for it in items:
                if isinstance(it, dict) and it.get("@type"):
                    types.add(it["@type"])
        except Exception:
            json_ok = False
    add("Valid JSON-LD (Article + BreadcrumbList)", json_ok and "Article" in types and "BreadcrumbList" in types, f"Types: {sorted(types)}")

    # 13. No inline styles in <main>
    main_el = soup.find("main")
    inline_styled = main_el.find_all(attrs={"style": True}) if main_el else []
    add("No inline style='' in <main>", len(inline_styled) == 0, f"{len(inline_styled)} element(s) with inline style")

    # 14. Duplicate-text check (12+ word runs and >15% shared sentences)
    words, sents = extract_article_words(soup)
    ngram_map, sent_map = build_corpus(path)
    my_ngrams = {" ".join(words[i:i + 12]) for i in range(len(words) - 11)} if len(words) >= 12 else set()
    my_sents = set(sents)
    ngram_dups = []
    sent_dups = []
    for other, ong in ngram_map.items():
        shared = my_ngrams & ong
        if shared:
            ngram_dups.append((other, len(shared)))
    for other, osents in sent_map.items():
        if my_sents:
            pct = (len(my_sents & osents) / len(my_sents)) * 100
            if pct > 15.0:
                sent_dups.append((other, round(pct, 1)))
    add("No 12+ word duplicate runs", len(ngram_dups) == 0, f"Matches: {ngram_dups[:3]}" if ngram_dups else "0 shared 12-word runs")
    add("<=15% shared sentences", len(sent_dups) == 0, f"Matches: {sent_dups[:3]}" if sent_dups else "0 pages >15%")

    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target", nargs="?", help="HTML file to check")
    ap.add_argument("--all", action="store_true", help="Check all HTML files")
    ap.add_argument("--no-net", action="store_true", help="Skip live HTTP 200 checks on external URLs")
    args = ap.parse_args()

    targets = sorted(glob.glob("*.html") + glob.glob("guides/*.html")) if args.all else ([args.target] if args.target else [])
    if not targets:
        ap.print_help()
        return 2

    any_fail = False
    for t in targets:
        p = Path(t)
        res = qa_file(p, check_net=not args.no_net)
        fails = [r for r in res if r[1] == "FAIL"]
        print(f"\n=== QA: {t} ({len(res) - len(fails)}/{len(res)} PASS) ===")
        for rule, status, detail in res:
            print(f"  [{status}] {rule}: {detail}")
        if fails:
            any_fail = True
    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main())
