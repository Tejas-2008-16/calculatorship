#!/usr/bin/env python3
"""Quality gate. Usage: python3 tools/check_article.py <slug> [--base GITREF]
Exit 0 = PASS, 1 = FAIL. Never weaken this file."""
import sys, re, os, subprocess
from bs4 import BeautifulSoup

MIN_WORDS, MIN_H2, MIN_TABLES, MIN_FAQ = 1500, 7, 2, 5
MIN_OFFICIAL, MIN_INTERNAL, MIN_EXAMPLES, MIN_WORDS_PER_H2 = 3, 4, 2, 130
OFFICIAL = r"(gov\.in|nic\.in|rbi\.org\.in|sebi\.gov\.in|amfiindia\.com|nseindia\.com|npstrust\.org\.in|indiapost\.gov\.in|epfindia\.gov\.in|incometax)"
BANNED = r"(?i)you should (invest|buy|choose)|best (mutual )?fund|guaranteed returns|risk-free|can't lose|in today's fast-paced|in this comprehensive guide"

def in_calc(el):
    for p in [el] + list(el.parents):
        if p is None or not hasattr(p, "get"): continue
        c = " ".join(p.get("class", [])) + " " + (p.get("id") or "")
        if "calc" in c.lower(): return True
    return False

def stats(html):
    s = BeautifulSoup(html, "html.parser")
    for t in s(["script", "style", "nav", "header", "footer", "noscript"]):
        t.decompose()
    m = s.find("main") or s.body
    txt = m.get_text(" ", strip=True)
    links = [a.get("href", "") for a in m.find_all("a")]
    qs = [e.get_text(" ", strip=True) for e in m.find_all(["h3", "h4", "summary", "dt", "button", "strong"])]
    heads = " ".join(h.get_text(" ", strip=True) for h in m.find_all(["h2", "h3"]))
    sents = [x.strip().lower() for x in re.split(r"(?<=[.!?])\s+", txt) if len(x.split()) >= 8]
    dup = len(sents) - len(set(sents))
    imgs = len(m.find_all(["img", "picture", "figure"])) + len([v for v in m.find_all("svg") if not in_calc(v)])
    h2 = len(m.find_all("h2"))
    return {
        "words": len(txt.split()), "h2": h2, "words_per_h2": round(len(txt.split()) / max(h2, 1)),
        "tables": len(m.find_all("table")),
        "faq_questions": len({q for q in qs if q.endswith("?")}),
        "official_links": len({l for l in links if re.search(OFFICIAL, l)}),
        "internal_links": len({l.split("#")[0] for l in links if l.startswith("/") and not l.startswith("//")}),
        "example_headings": len(re.findall(r"(?i)example|scenario|worked|case", heads)),
        "placeholders": len(re.findall(r"\[OWNER INPUT|\bUNVERIFIED\b|\bTODO\b|lorem ipsum", txt)),
        "banned_phrases": len(re.findall(BANNED, txt)),
        "duplicate_sentences": dup, "images": imgs,
    }

slug = sys.argv[1].replace(".html", "")
base = sys.argv[sys.argv.index("--base") + 1] if "--base" in sys.argv else "HEAD"
now = stats(open(f"{slug}.html", encoding="utf-8").read())
old = subprocess.run(["git", "show", f"{base}:{slug}.html"], capture_output=True, text=True).stdout
base_words = stats(old)["words"] if old else 0
rp = f"research/{slug}.md"
research = open(rp, encoding="utf-8").read() if os.path.exists(rp) else ""
research_urls = len(set(re.findall(r"https?://[^\s)>\]]+", research)))
fails = []
if not research: fails.append(f"missing {rp} (research must exist first)")
elif research_urls < 4: fails.append(f"research has {research_urls} source URLs < 4")
elif not re.search(r"20\d\d-\d\d-\d\d", research): fails.append("research has no 'checked' date (YYYY-MM-DD)")
if now["words"] < MIN_WORDS: fails.append(f"words {now['words']} < {MIN_WORDS}")
if now["words"] < base_words: fails.append(f"shorter than base ({base_words})")
if now["words_per_h2"] < MIN_WORDS_PER_H2: fails.append(f"avg words per H2 {now['words_per_h2']} < {MIN_WORDS_PER_H2} (sections too thin)")
if now["h2"] < MIN_H2: fails.append(f"h2 {now['h2']} < {MIN_H2}")
if now["tables"] < MIN_TABLES: fails.append(f"tables {now['tables']} < {MIN_TABLES}")
if now["faq_questions"] < MIN_FAQ: fails.append(f"faq questions {now['faq_questions']} < {MIN_FAQ}")
if now["official_links"] < MIN_OFFICIAL: fails.append(f"official links {now['official_links']} < {MIN_OFFICIAL}")
if now["internal_links"] < MIN_INTERNAL: fails.append(f"internal links {now['internal_links']} < {MIN_INTERNAL}")
if now["example_headings"] < MIN_EXAMPLES: fails.append(f"example/scenario headings {now['example_headings']} < {MIN_EXAMPLES}")
if now["placeholders"]: fails.append("placeholder text visible on page")
if now["banned_phrases"]: fails.append("advice/guarantee/filler phrases found")
if now["duplicate_sentences"] > 2: fails.append(f"{now['duplicate_sentences']} duplicated sentences (padding)")
if now["images"]: fails.append(f"{now['images']} image/figure/svg elements in article body (no images allowed)")
print(slug, now, "base_words", base_words, "research_urls", research_urls)
print("PASS" if not fails else "FAIL: " + "; ".join(fails))
sys.exit(1 if fails else 0)
