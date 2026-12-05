#!/usr/bin/env python3
"""SEO gate. Usage: python3 tools/check_seo.py <slug>. Targets come from tools/targets.json. Never weaken."""
import sys, re, json
from bs4 import BeautifulSoup

STOP = set("a an the of in on for to is are do does how what which who why can should my me i you your and or vs with by at from it be this that about if as per".split())
def words(t): return [w for w in re.findall(r"[a-z0-9]+", t.lower()) if w not in STOP]
def cover(q, text):
    qw = set(words(q)); return len(qw & set(words(text))) / max(len(qw), 1)

slug = sys.argv[1].replace(".html", "")
t = json.load(open("tools/targets.json"))[slug]
main_q, queries = t["main"], t["queries"]
soup = BeautifulSoup(open(f"{slug}.html", encoding="utf-8").read(), "html.parser")
art = soup.find("article", class_="article-main")
fails = []
title = soup.title.get_text(strip=True) if soup.title else ""
meta = (soup.find("meta", attrs={"name": "description"}) or {}).get("content", "")
h1 = art.find("h1").get_text(" ", strip=True)
if not 30 <= len(title) <= 62: fails.append(f"title length {len(title)} (need 30-62)")
if cover(main_q, title) < 0.6: fails.append("title does not contain the main query words")
if not 140 <= len(meta) <= 160: fails.append(f"meta description length {len(meta)} (need 140-160)")
if cover(main_q, meta) < 0.6: fails.append("meta description does not contain the main query words")
if cover(main_q, h1) < 0.6: fails.append("H1 does not contain the main query words")
paras = [p.get_text(" ", strip=True) for p in art.find_all("p") if not p.find_parent(class_=["byline", "notice", "author-box"]) and "article-summary" not in p.get("class", [])]
intro = " ".join(" ".join(paras[:2]).split()[:120])
if cover(main_q, intro) < 0.6: fails.append("main query words missing from the first 120 words")
heads = [h.get_text(" ", strip=True) for h in art.find_all(["h2", "h3"])]
for q in queries:
    if max([cover(q, h) for h in heads] or [0]) < 0.6: fails.append(f"no H2/H3/FAQ question covers: '{q[:60]}'")
body = art.get_text(" ", strip=True).lower()
if body.count(main_q.lower()) > 8: fails.append("main query repeated more than 8 times (keyword stuffing)")
print(slug, "PASS" if not fails else "FAIL: " + "; ".join(fails))
sys.exit(1 if fails else 0)
