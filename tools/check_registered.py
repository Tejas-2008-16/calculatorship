#!/usr/bin/env python3
"""Usage: python3 tools/check_registered.py <slug>. Checks sitemap, blog card, search index, inbound links. Never weaken."""
import sys, re, json, glob
slug = sys.argv[1].replace(".html", "")
fails = []
if f"<loc>https://www.calculatorship.in/{slug}</loc>" not in open("sitemap.xml", encoding="utf-8").read(): fails.append("not in sitemap.xml")
if f'<a href="/{slug}">' not in open("blog.html", encoding="utf-8").read(): fails.append("no card in blog.html")
if not any(e["url"] == f"/{slug}" for e in json.load(open("search-index.json", encoding="utf-8"))): fails.append("not in search-index.json")
inbound = [f for f in glob.glob("*.html") if f not in (f"{slug}.html", "blog.html", "sitemap.html", "index.html", "404.html") and f'href="/{slug}"' in open(f, encoding="utf-8").read()]
if len(inbound) < 3: fails.append(f"only {len(inbound)} other pages link to it (need 3+)")
print(slug, "PASS" if not fails else "FAIL: " + "; ".join(fails), "| inbound:", len(inbound))
sys.exit(1 if fails else 0)
