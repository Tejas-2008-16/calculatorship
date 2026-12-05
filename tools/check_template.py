#!/usr/bin/env python3
"""Template gate. Usage: python3 tools/check_template.py <slug>. Exit 0 = PASS. Never weaken."""
import sys, re, glob, json
from bs4 import BeautifulSoup

slug = sys.argv[1].replace(".html", "")
soup = BeautifulSoup(open(f"{slug}.html", encoding="utf-8").read(), "html.parser")
css = set()
for f in glob.glob("assets/css/*.css") + ["style.css"]:
    css |= set(re.findall(r"\.([a-zA-Z][\w-]*)", open(f, encoding="utf-8").read()))
redirects = {x["source"].rstrip("/") for x in json.load(open("vercel.json"))["redirects"]}
pages = {f[:-5] for f in glob.glob("*.html")}
fails = []
arts = soup.find_all("article")
main = soup.find("article", class_="article-main")
if not main: sys.exit(print(slug, "FAIL: no article.article-main") or 1)
if len(arts) != 1: fails.append(f"{len(arts)} <article> tags (must be exactly 1, no nesting)")
for sel, name in [(".article-top-bar", "back bar"), (".article-cat", "category"), (".article-summary", "summary"),
                  (".byline", "byline"), (".notice", "disclaimer notice"), (".faq-section", "faq section"), (".author-box", "author box")]:
    if not main.select_one(sel): fails.append(f"missing {name} ({sel})")
by = main.select_one(".byline")
if by and len(by.find_all("time")) < 1: fails.append("byline has no <time> dates")
txt = main.get_text(" ", strip=True)
if re.search(r"Last reviewed|Published: [A-Z][a-z]+ 20\d\d \|", txt): fails.append("fake 'Last reviewed'/'Published: Month YYYY |' meta line")
used = {c for e in main.find_all(True) for c in e.get("class", [])}
und = sorted(c for c in used if c not in css)
if und: fails.append(f"classes with no CSS: {und}")
faq = main.select(".faq-section .faq-item")
if len(faq) < 5: fails.append(f"{len(faq)} .faq-item blocks < 5")
if any(not (i.find("h3") and i.find("p")) for i in faq): fails.append("faq-item without h3+p")
h2s = [h for h in main.find_all("h2") if not h.find_parent(class_="faq-section")]
noid = [h.get_text(strip=True)[:40] for h in h2s if not h.get("id")]
if noid: fails.append(f"h2 without id: {noid[:3]}")
toc = soup.select_one("aside.article-toc")
if not toc: fails.append("no aside.article-toc")
else:
    hrefs = [a["href"][1:] for a in toc.find_all("a") if a.get("href", "").startswith("#")]
    ids = {h["id"] for h in main.find_all(["h2", "section"]) if h.get("id")}
    bad = [h for h in hrefs if h not in ids]
    if bad: fails.append(f"TOC links to missing ids: {bad[:4]}")
    miss = [h["id"] for h in h2s if h.get("id") and h["id"] not in hrefs]
    if miss: fails.append(f"h2 ids not in TOC: {miss[:4]}")
unwrapped = [t for t in main.find_all("table") if not t.find_parent(class_="table-wrap")]
if unwrapped: fails.append(f"{len(unwrapped)} tables not inside .table-wrap")
broken = []
for a in main.find_all("a"):
    u = a.get("href", "")
    if u.startswith("/") and not u.startswith("//"):
        p = u.split("#")[0].split("?")[0].rstrip("/")
        if p and p not in redirects and p[1:] not in pages: broken.append(u)
if broken: fails.append(f"broken internal links: {sorted(set(broken))}")
print(slug, "PASS" if not fails else "FAIL: " + "; ".join(fails))
sys.exit(1 if fails else 0)
